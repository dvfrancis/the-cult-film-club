"""
Smaller WebP copies of the release artwork (issue #150).

A cover is a 500 x 627 PNG of 130 to 217 KB, and no page shows one wider
than about 300 CSS pixels. Each image therefore gets two WebP copies, 240
and 480 pixels wide, stored next to the original:

    releases/<id>          the original, unchanged
    releases/<id>-w240     WebP, 240 px wide
    releases/<id>-w480     WebP, 480 px wide

Templates offer all three in a srcset (see templatetags/release_images.py),
and only once Images.has_variants is True, so a row never points a browser
at a copy that was not written.

The copies are written through the storage API, so tests can swap S3 for
an in-memory storage, and so django-storages puts AWS_LOCATION in front of
each key exactly as it does for the original.
"""

import logging
from io import BytesIO

from django.core.files.base import ContentFile
from PIL import Image, ImageOps

logger = logging.getLogger(__name__)

# Widths of the copies, smallest first. 240 covers every card and basket
# line at 1x, 480 covers them at 2x and the release page at 1x.
VARIANT_WIDTHS = (240, 480)

# The width the srcset claims for the original. Every cover is 500 px wide,
# and the templates already hard-code width="500" height="627". A wider
# upload would only make the browser fetch it a little more often than it
# needs to; it never shows the wrong picture.
ORIGINAL_WIDTH = 500

# About 80 keeps the artwork free of visible blocking at these sizes.
WEBP_QUALITY = 80

# The keys carry no file extension, so S3 has nothing to infer a type from.
# A wrong type is invisible until a browser offers a download instead of
# showing the image, so it is set explicitly, as the Cloudinary copy did
# for the originals.
CONTENT_TYPE = "image/webp"

# The instance role may write releases/ and profiles/ only, and has no
# delete permission (infra/media-permissions.yaml). The holding image under
# site/ is shared and must never get copies written beside it.
WRITABLE_PREFIX = "releases/"


class VariantError(Exception):
    """A variant could not be made for a reason worth reporting."""


def variant_name(name, width):
    """The storage key of the copy of `name` that is `width` px wide."""
    return f"{name}-w{width}"


def can_have_variants(image):
    """True when the image is release artwork the application may write."""
    name = image.image.name or ""
    return name.startswith(WRITABLE_PREFIX)


def _encode(source, width):
    """Return the WebP bytes of `source` scaled to `width` px wide."""
    height = round(source.height * width / source.width)
    resized = source.resize((width, height), Image.LANCZOS)
    buffer = BytesIO()
    resized.save(buffer, format="WEBP", quality=WEBP_QUALITY, method=6)
    return buffer.getvalue()


def _open_source(image, storage):
    with storage.open(image.image.name, "rb") as handle:
        source = Image.open(handle)
        source.load()
    source = ImageOps.exif_transpose(source)
    # WebP holds RGB or RGBA. Palette PNGs keep their transparency.
    has_alpha = source.mode in ("RGBA", "LA") or (
        source.mode == "P" and "transparency" in source.info
    )
    return source.convert("RGBA" if has_alpha else "RGB")


def make_variants(image, storage=None):
    """
    Write the WebP copies of one Images row and return their keys.

    Raises VariantError, or whatever the storage raises, on failure. It
    does not touch has_variants; see make_variants_and_flag.

    Safe to repeat. AWS_S3_FILE_OVERWRITE is False, so saving to a key that
    exists would land on a new, random key that no template asks for. A
    copy that exists from an earlier run is kept instead. Each key belongs
    to one original only, because an original never reuses a key.
    """
    storage = storage or image.image.storage
    name = image.image.name or ""
    if not name.startswith(WRITABLE_PREFIX):
        raise VariantError(f"{name or '(empty)'} is not under releases/")

    source = _open_source(image, storage)
    if source.width < max(VARIANT_WIDTHS):
        # Never upscale. A copy narrower than its name says would make the
        # srcset width descriptors lie, so the row keeps the original only.
        raise VariantError(
            f"{name} is {source.width} px wide, narrower than "
            f"{max(VARIANT_WIDTHS)} px"
        )

    keys = []
    for width in VARIANT_WIDTHS:
        key = variant_name(name, width)
        keys.append(key)
        if storage.exists(key):
            continue
        content = ContentFile(_encode(source, width))
        # S3Storage reads content_type when the key gives it nothing to
        # guess from, which is always the case here.
        content.content_type = CONTENT_TYPE
        saved = storage.save(key, content)
        if saved != key:
            raise VariantError(f"{key} was stored as {saved}")
    return keys


def mark_has_variants(image):
    """
    Set has_variants on the row, if it still holds the same image.

    A queryset update rather than save(), so Images.save does not run
    again, and filtered on the image name, so a replacement uploaded in
    the meantime is not marked with copies of its predecessor.
    """
    type(image).objects.filter(
        pk=image.pk, image=image.image.name
    ).update(has_variants=True)
    image.has_variants = True


def make_variants_and_flag(image, storage=None):
    """
    Make the copies and set has_variants, and never raise.

    Used on upload. A failure here must not lose the upload itself, which
    is already stored: the row keeps has_variants False, the page keeps
    serving the original, and make_image_variants can retry later.
    """
    try:
        make_variants(image, storage)
    except Exception:
        logger.exception(
            "Could not make image variants for %s (Images %s)",
            image.image.name,
            image.pk,
        )
        return False
    mark_has_variants(image)
    return True
