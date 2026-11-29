"""Views for the privacy policy, the sitemap and robots.txt."""

from django.contrib.sites.requests import RequestSite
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
    and Site 1 still holds thecultfilmclub.up.railway.app from the Railway
    era. That record belongs to the home app's migration, so rather than
    rewrite it from here, the domain comes from the Host header. That is
    safe because ALLOWED_HOSTS rejects any host it does not list before a
    view runs, and it means each environment lists its own addresses.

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
