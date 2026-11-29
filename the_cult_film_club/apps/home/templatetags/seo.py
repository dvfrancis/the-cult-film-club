"""
Tags for the canonical, Open Graph and Twitter card markup in base.html.

Added with issue #148.
"""

import html
from urllib.parse import urlencode

from django import template
from django.conf import settings
from django.utils.html import escape
from django.utils.safestring import mark_safe

from the_cult_film_club.apps.home.views import KEEP_BANNER

register = template.Library()

# Google cuts a meta description at about this many characters
DESCRIPTION_LIMIT = 160


class CaptureNode(template.Node):
    def __init__(self, nodelist, var_name):
        self.nodelist = nodelist
        self.var_name = var_name

    def render(self, context):
        # The output is decoded back to plain text, and autoescape encodes
        # it again wherever it is printed. Keeping it as rendered HTML would
        # be wrong in an attribute: a page title such as
        # Search results for "x" holds literal quotes, which are harmless
        # in <title> but end a content="" value early.
        context[self.var_name] = html.unescape(
            self.nodelist.render(context)
        ).strip()
        return ""


@register.tag
def capture(parser, token):
    """
    Render the enclosed template into a variable instead of the page.

        {% capture page_title %}{% block extra_title %}{% endblock %}
        {% endcapture %}

    Django will not render one block twice, and the page title and the
    description each appear in more than one tag. A child template fills
    the block once, and base.html prints the variable wherever it needs
    it. Blocks inside the tag still take overrides, because the extends
    machinery finds them through `nodelist`.
    """
    bits = token.split_contents()
    if len(bits) != 2:
        raise template.TemplateSyntaxError(
            "'capture' takes one argument: the variable name"
        )
    nodelist = parser.parse(("endcapture",))
    parser.delete_first_token()
    return CaptureNode(nodelist, bits[1])


@register.filter
def fit_description(value, limit=DESCRIPTION_LIMIT):
    """
    Shorten escaped text to `limit` characters without cutting a word.

    The limit applies to the text a reader sees, so entities such as
    &#x27; are decoded before the count and escaped again after it. Text
    that is too long ends at the last whole word, with an ellipsis.
    """
    text = " ".join(html.unescape(str(value)).split())
    limit = int(limit)
    if len(text) > limit:
        # One character is kept back for the ellipsis
        cut = text[:limit - 1]
        if text[limit - 1] != " " and " " in cut:
            cut = cut.rsplit(" ", 1)[0]
        text = cut.rstrip(" ,;:.") + "…"
    return mark_safe(escape(text))


@register.simple_tag(takes_context=True)
def canonical_url(context):
    """
    The absolute URL of the current path, without most of the query.

    A filtered catalogue page such as /releases/?q=x is the same page as
    /releases/ to a search engine, so both name the path alone. The page
    number stays: page 2 of the catalogue lists other releases, and
    Google says a paginated series must not point at its first page. In
    production the scheme comes out as https: TLS ends at nginx, and
    SECURE_PROXY_SSL_HEADER tells Django the request arrived secure.

    Returns an empty string when no request is in the context, so a
    template rendered without one prints no tag rather than raising.
    """
    request = context.get("request")
    if request is None:
        return ""
    path = request.path
    page = request.GET.get("page", "")
    if page.isdigit() and int(page) > 1:
        path += "?" + urlencode({"page": int(page)})
    return request.build_absolute_uri(path)


@register.simple_tag
def default_share_image():
    """
    The image a shared link shows when the page names none of its own.

    The Keep banner already heads the home page. It lives under site/,
    which the application never writes, so the address cannot change
    under a running page. MEDIA_URL is absolute, as Open Graph requires.
    """
    return f"{settings.MEDIA_URL}{KEEP_BANNER['image']}"
