"""
Project-wide middleware.

PermissionsPolicyMiddleware was added with issue #149. The audit after the
redesign in #106 found every other security header present (HSTS,
X-Content-Type-Options, X-Frame-Options, Referrer-Policy) and this one
missing. Django 5.2 has no setting for it, so it lives here.

ContentSecurityPolicyMiddleware was added with issue #166. A wrong policy
can stop Stripe payments, so it ran in report-only mode for two weeks: the
browser reported what the policy would block to /csp-report/ and blocked
nothing. The reports showed only expected sources, so CSP_REPORT_ONLY is now
False and the same policy is enforced. See settings.CONTENT_SECURITY_POLICY.
"""

from django.conf import settings


def serialise_permissions_policy(policy):
    """
    Turn {"camera": [], "payment": ["self", "https://x"]} into the header's
    structured-field form: camera=(), payment=(self "https://x").

    The keyword self is a bare token and origins are quoted strings, which is
    what the spec requires; quoting self would make it an origin that never
    matches anything.
    """
    directives = []
    for feature, allowlist in policy.items():
        members = " ".join(
            item if item in ("self", "*") else '"%s"' % item
            for item in allowlist
        )
        directives.append("%s=(%s)" % (feature, members))
    return ", ".join(directives)


class PermissionsPolicyMiddleware:
    """
    Add a Permissions-Policy header to every response.

    The value comes from settings.PERMISSIONS_POLICY, so the policy changes
    in one place. It is serialised once, at startup, rather than per request.
    """

    header = "Permissions-Policy"

    def __init__(self, get_response):
        self.get_response = get_response
        self.value = serialise_permissions_policy(
            getattr(settings, "PERMISSIONS_POLICY", {})
        )

    def __call__(self, request):
        response = self.get_response(request)
        # A view that sets its own policy knows better than the site-wide
        # default, so it is left alone rather than overwritten.
        if self.value and self.header not in response:
            response[self.header] = self.value
        return response


def serialise_csp(policy):
    """
    Turn {"default-src": ["'self'"], "object-src": ["'none'"]} into
    default-src 'self'; object-src 'none'.

    Keywords such as 'self' keep their single quotes in the settings, as
    the header needs them. A directive with an empty list is written alone,
    which suits upgrade-insecure-requests and similar.
    """
    return "; ".join(
        " ".join([directive, *sources]) if sources else directive
        for directive, sources in policy.items()
    )


class ContentSecurityPolicyMiddleware:
    """
    Add a Content-Security-Policy header to HTML responses (issue #166).

    Only HTML: a policy on an image or a stylesheet has no page to protect,
    and leaving them out keeps static responses small. While
    settings.CSP_REPORT_ONLY is True the header is the -Report-Only form.

    Browsers send reports two ways. report-uri is the older one and the
    only one Firefox and Safari use. report-to names an endpoint from the
    Reporting-Endpoints header, which Chromium prefers. Both point at the
    same view, legal.views.csp_report.
    """

    endpoint_name = "csp-endpoint"

    def __init__(self, get_response):
        self.get_response = get_response
        report_only = getattr(settings, "CSP_REPORT_ONLY", True)
        self.header = (
            "Content-Security-Policy-Report-Only"
            if report_only
            else "Content-Security-Policy"
        )
        policy = dict(getattr(settings, "CONTENT_SECURITY_POLICY", {}))
        report_uri = getattr(settings, "CSP_REPORT_URI", "")
        if report_uri:
            policy["report-uri"] = [report_uri]
            policy["report-to"] = [self.endpoint_name]
        self.value = serialise_csp(policy) if policy else ""
        self.report_uri = report_uri

    def __call__(self, request):
        response = self.get_response(request)
        content_type = response.get("Content-Type", "")
        if (
            self.value
            and content_type.startswith("text/html")
            and "Content-Security-Policy" not in response
            and "Content-Security-Policy-Report-Only" not in response
        ):
            response[self.header] = self.value
            if self.report_uri:
                # Absolute, because every example in Chromium's Reporting
                # API docs is, and a dropped endpoint would mean no reports
                # from Chromium at all. report-uri above may stay relative.
                endpoint = request.build_absolute_uri(self.report_uri)
                response["Reporting-Endpoints"] = (
                    f'{self.endpoint_name}="{endpoint}"'
                )
        return response
