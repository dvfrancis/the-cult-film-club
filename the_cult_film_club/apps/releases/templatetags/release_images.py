"""
srcset and sizes for release artwork (issue #150).

Every template that shows a cover puts one of these tags inside its <img>,
and keeps its own src, width, height, alt, loading and fetchpriority:

    {% load release_images %}
    <img src="{{ image.image.url }}" {% cover_srcset image "card" %} ...>

The tag prints nothing unless the image has its WebP copies and a recorded
source width, so a row that has not been backfilled yet serves the original
exactly as before.
"""

from django import template
from django.utils.html import format_html

from ..variants import variant_name, variant_widths

register = template.Library()

# What each layout's <img> measures in CSS px, as a sizes attribute.
#
# Measured in Chrome on a dev server with the production catalogue, by
# reading the img's offsetWidth at viewport widths from 360 to 1920, on
# both sides of each breakpoint, then fitting a straight line between the
# breakpoints. The breakpoints are the max-width media queries in
# static/css (600, 700 and 900 px). Each line is within 12 px of every
# measurement, which is small next to the steps between the copies (240
# and 480 px, or the original's width). Measured at 390 / 768 / 1440:
#
#   card      home "also playing" grid, five across     147 / 320 / 231
#   catalogue /releases/ grid, four across              144 / 317 / 297
#   feature   home double bill covers                   137 / 239 / 218
#   detail    release page main image                   250 / 346 / 522
#   thumb     release page gallery thumbnails            66 /  66 /  66
#   vault     wishlist grid on the account page         144 / 199 / 199
#   ticket    basket lines                               68 /  84 /  84
#   line      checkout summary and receipt lines         44 /  44 /  44
#   toast     the basket list in the "added" toast       40 /  40 /  40
#
# If the CSS for one of these changes, measure again and change it here.
SIZES = {
    "card": "(max-width: 900px) calc(46vw - 30px), calc(19.3vw - 44px)",
    "catalogue": (
        "(max-width: 900px) calc(46vw - 30px), calc(24.2vw - 48px)"
    ),
    "feature": (
        "(max-width: 600px) calc(40vw - 14px), "
        "(max-width: 900px) calc(32vw - 6px), "
        "calc(16.5vw - 22px)"
    ),
    "detail": (
        "(max-width: 600px) 250px, (max-width: 900px) 346px, "
        "calc(38.8vw - 25px)"
    ),
    "thumb": "66px",
    "vault": "(max-width: 600px) calc(46vw - 30px), 240px",
    "ticket": "(max-width: 700px) 68px, 84px",
    "line": "48px",
    "toast": "40px",
}


def srcset_for(image):
    """
    The srcset value for an Images row, or "" when it has no copies.

    The copies come from the original's recorded width (issue #150), so
    each width descriptor is true. The original follows only when it is
    wider than the largest copy, so a screen that needs more than 480 px
    still gets the full image. A narrower original has a WebP copy at its
    own width, which replaces it in the srcset; src still names it.

    A row with has_variants True and no source_width was marked before
    the width was recorded. It is not ready, so it prints nothing until
    make_image_variants records the width.
    """
    if not image or not getattr(image, "has_variants", False):
        return ""
    source_width = getattr(image, "source_width", None)
    if not source_width:
        return ""
    field = image.image
    widths = variant_widths(source_width)
    candidates = [
        f"{field.storage.url(variant_name(field.name, width))} {width}w"
        for width in widths
    ]
    if source_width > max(widths):
        candidates.append(f"{field.url} {source_width}w")
    return ", ".join(candidates)


def _sizes(layout):
    try:
        return SIZES[layout]
    except KeyError:
        # A typo in a template would otherwise drop the srcset silently.
        raise template.TemplateSyntaxError(
            f"Unknown cover layout {layout!r}; use one of {sorted(SIZES)}"
        )


@register.simple_tag
def cover_srcset(image, layout):
    """Print srcset and sizes attributes for the image, or nothing."""
    sizes = _sizes(layout)
    srcset = srcset_for(image)
    if not srcset:
        return ""
    return format_html('srcset="{}" sizes="{}"', srcset, sizes)


@register.simple_tag
def cover_gallery_data(image, layout):
    """
    The same pair as data attributes, for a gallery thumbnail.

    static/js/releases.js copies them onto the main image when the
    thumbnail is chosen, and removes the main image's srcset when they
    are absent, so the swapped-in picture is never hidden behind the
    srcset of the one before.
    """
    sizes = _sizes(layout)
    srcset = srcset_for(image)
    if not srcset:
        return ""
    return format_html(
        'data-gallery-srcset="{}" data-gallery-sizes="{}"', srcset, sizes
    )
