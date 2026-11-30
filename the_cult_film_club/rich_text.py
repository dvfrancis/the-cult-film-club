"""
Clean HTML that users write in the rich text fields (issue #164).

CKEditor runs in the browser. It shapes what an honest user types, and it
cannot stop anyone posting the form with any HTML they like. The server
stored that HTML as sent, and the templates printed it with |safe, so a
review could carry a script that ran for every visitor to the release.

clean_html keeps only what the CKEditor toolbars in settings.py can make.
It is used in two places, so neither alone has to be perfect:

- Each model's save() cleans its rich text fields before they are stored.
- The clean_html template filter cleans them again when they are shown.
  That also covers the rows stored before this fix.

nh3 is a binding to the Rust ammonia library, a maintained HTML sanitiser.
"""

import nh3

# The tags the two CKEditor toolbars produce: headings, paragraphs, bold,
# italic, underline, strikethrough, lists, links and block quotes.
# CKEditor writes <s> for strikethrough and <u> for underline. <b> and <i>
# come from text pasted into the editor.
ALLOWED_TAGS = {
    "p", "br",
    "h1", "h2", "h3", "h4",
    "strong", "b", "em", "i", "u", "s",
    "ul", "ol", "li",
    "blockquote",
    "a",
}

# Only a link keeps an attribute. Everything else, style and class
# included, goes. CKEditor's indent button writes style="margin-left", and
# losing it only flattens the indent.
ALLOWED_ATTRIBUTES = {"a": {"href", "title"}}

# javascript: and data: links are dropped with their href.
ALLOWED_URL_SCHEMES = {"http", "https", "mailto"}


def clean_html(value):
    """Return `value` with every tag and attribute off the allowlist gone."""
    if not value:
        return value
    return nh3.clean(
        str(value),
        tags=ALLOWED_TAGS,
        attributes=ALLOWED_ATTRIBUTES,
        url_schemes=ALLOWED_URL_SCHEMES,
        # nh3 adds rel="noopener noreferrer" to every link, so a link in a
        # review cannot reach back into this page through window.opener.
        link_rel="noopener noreferrer",
    )


def clean_fields(instance, *names):
    """Clean the named rich text fields on a model instance in place."""
    for name in names:
        setattr(instance, name, clean_html(getattr(instance, name)))
