"""
Views for the privacy policy, the sitemap, robots.txt and the CSP report
endpoint.
"""

import json
import logging
import re
from urllib.parse import urlsplit

from django.contrib.sites.requests import RequestSite
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from django.shortcuts import render
from django.template.response import TemplateResponse

from .sitemaps import SITEMAPS


def privacy(request):
    """Render the privacy policy."""
    return render(request, "legal/privacy.html")


def sitemap(request):
    """
    Render /sitemap.xml with addresses built from the request's own host.

    Django's stock sitemap view takes its domain from the Sites framework,
    which holds one domain for every environment. Here the domain comes
    from the Host header instead, so local, staging and live each list
    their own addresses. That is safe because ALLOWED_HOSTS rejects any
    host it does not list before a view runs.

    The protocol is fixed to https on each sitemap class. Behind nginx the
    request Django sees can look like plain HTTP, and production only
    answers on https anyway.
    """
    site = RequestSite(request)
    urlset = []
    for sitemap_class in SITEMAPS.values():
        urlset.extend(sitemap_class().get_urls(site=site))
    return TemplateResponse(
        request,
        "sitemap.xml",
        {"urlset": urlset},
        content_type="application/xml",
    )


def robots_txt(request):
    """Serve robots.txt as plain text from templates/robots.txt."""
    return render(request, "robots.txt", content_type="text/plain")


csp_logger = logging.getLogger("the_cult_film_club.csp")

# A browser report is a few hundred bytes. Anything far larger is not one.
CSP_REPORT_MAX_BYTES = 16 * 1024

# Path segments that look like tokens: password reset keys, email
# confirmation keys, unsubscribe tokens. They are replaced before a path is
# logged, so the log never holds a working link.
TOKEN_SEGMENT = re.compile(r"/[A-Za-z0-9_:\-]{20,}")


def _safe_url(value):
    """Keep the origin and path of a URL, without the query or tokens."""
    if not value:
        return ""
    value = str(value)
    if "://" not in value:
        # Keywords the browser sends in place of a URL: inline, eval, data
        return value[:40]
    parts = urlsplit(value)
    path = TOKEN_SEGMENT.sub("/<token>", parts.path)
    return f"{parts.scheme}://{parts.netloc}{path}"[:200]


def _violations(payload):
    """
    Yield one dict per violation, from either report format.

    report-uri posts {"csp-report": {...}} with hyphenated keys.
    report-to posts a list of {"type": "csp-violation", "body": {...}} with
    camelCase keys. A report-to item can also come alone, not in a list.
    The only real-browser reports in the first week (Chrome on an iPhone,
    which uses WebKit) were dropped without a log line, and a lone item is
    the likely cause, so it is accepted too.
    """
    if isinstance(payload, dict) and payload.get("type") == "csp-violation":
        payload = [payload]
    if isinstance(payload, dict) and "csp-report" in payload:
        r = payload["csp-report"] or {}
        yield {
            "page": r.get("document-uri"),
            "directive": r.get("effective-directive")
            or r.get("violated-directive"),
            "blocked": r.get("blocked-uri"),
            "source": r.get("source-file"),
            "line": r.get("line-number"),
        }
    elif isinstance(payload, list):
        for item in payload:
            if not isinstance(item, dict):
                continue
            if item.get("type") != "csp-violation":
                continue
            b = item.get("body") or {}
            yield {
                "page": b.get("documentURL"),
                "directive": b.get("effectiveDirective"),
                "blocked": b.get("blockedURL"),
                "source": b.get("sourceFile"),
                "line": b.get("lineNumber"),
            }


def _shape(payload):
    """
    Describe a body the view cannot read, without any of its values.

    Only the JSON type, the key names and any report "type" are kept, so
    the line shows which format a browser sent and holds no URL or token.
    """
    def keys(d):
        return sorted(str(k)[:40] for k in d)[:10]

    if isinstance(payload, dict):
        return {"json": "object", "keys": keys(payload)}
    if isinstance(payload, list):
        items = [i for i in payload if isinstance(i, dict)][:5]
        return {
            "json": "array",
            "length": len(payload),
            "types": [str(i.get("type"))[:40] for i in items],
            "keys": keys(items[0]) if items else [],
        }
    return {"json": type(payload).__name__ if payload is not None
            else "unparsed"}


@csrf_exempt
@require_POST
def csp_report(request):
    """
    Log Content-Security-Policy violation reports (issue #166).

    Browsers post these without a CSRF token or a session, so the view is
    CSRF exempt. It stores nothing and logs no IP address or query string.
    Each violation is one JSON line from the the_cult_film_club.csp logger,
    so on the server:

        journalctl -u cultfilmclub | grep the_cult_film_club.csp

    A body that yields no violation is logged as one "unread" line that
    gives its outline only (see _shape), so a format the view does not
    know shows up in the same grep instead of vanishing.

    It always answers 204, so a malformed report gives a sender nothing
    to learn from.
    """
    body = request.body[:CSP_REPORT_MAX_BYTES + 1]
    if len(body) > CSP_REPORT_MAX_BYTES:
        csp_logger.warning(json.dumps({"unread": {"json": "too large"}}))
        return HttpResponse(status=204)
    try:
        payload = json.loads(body)
    except ValueError:
        payload = None
    logged = False
    for v in _violations(payload):
        logged = True
        csp_logger.warning(json.dumps({
            "page": _safe_url(v["page"]),
            "directive": str(v["directive"] or "")[:60],
            "blocked": _safe_url(v["blocked"]),
            "source": _safe_url(v["source"]),
            "line": v["line"] if isinstance(v["line"], int) else None,
        }))
    if not logged:
        unread = _shape(payload)
        unread["content_type"] = request.content_type[:60]
        csp_logger.warning(json.dumps({"unread": unread}))
    return HttpResponse(status=204)
