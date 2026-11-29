"""
Project-wide middleware.

PermissionsPolicyMiddleware was added with issue #149. The audit after the
redesign in #106 found every other security header present (HSTS,
X-Content-Type-Options, X-Frame-Options, Referrer-Policy) and this one
missing. Django 5.2 has no setting for it, so it lives here.

Content-Security-Policy is deliberately not set here or anywhere else. A
wrong policy can stop Stripe payments, and payments cannot be exercised
locally because development has no Stripe keys. It needs a staging site to
be tested on first.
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
