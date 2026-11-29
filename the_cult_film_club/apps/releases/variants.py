"""
Smaller WebP copies of the release artwork (issue #150).

No page shows a cover wider than about 300 CSS pixels, and the originals
are PNGs of 83 to 218 KB. Each image therefore gets WebP copies stored next
to the original, at the widths that variant_widths() allows:

    releases/<id>          the original, unchanged
    releases/<id>-w240     WebP, 240 px wide
    releases/<id>-w480     WebP, 480 px wide

Most originals are narrower than 480 px (220 to 250 px, a few 340 to 432),
so the first version, which wrote copies for 480 px and wider only, missed
154 of 161 images. A narrow original now gets a copy at each standard
width it can fill, plus a copy at its own width. That copy is the same
size as the original, re-encoded as WebP, and holds most of the saving:

    500 px original   -w240, -w480
    432 px original   -w240, -w432
    250 px original   -w240, -w250
    220 px original   -w220

Images.source_width records the width of the original, so the srcset can
name each copy and give its true width. Templates offer the copies (see
templatetags/release_images.py) only once Images.has_variants is True and
source_width is set, so a row never points a browser at a copy that was not
written.

The copies are written through the storage API, so tests can swap S3 for
an in-memory storage, and so django-storages puts AWS_LOCATION in front of
each key exactly as it does for the original.
"""

import logging
from io import BytesIO

from django.core.files.base import ContentFile
from PIL import Image, ImageOps

logger = logging.getLogger(__name__)

# The standard widths of the copies, smallest first. 240 covers every card
# and basket line at 1x, 480 covers them at 2x and the release page at 1x.
# An original gets only the ones it is wide enough for; see variant_widths.
VARIANT_WIDTHS = (240, 480)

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


def variant_widths(source_width):
    """
    The widths of the copies for an original `source_width` px wide.

    Every standard width that is not wider than the original, plus the
    original's own width when it is narrower than the largest standard
    width (issue #150). Never wider than the original, so a copy is never
    upscaled and every srcset width descriptor is true.

        500 -> (240, 480)     432 -> (240, 432)
        250 -> (240, 250)     240 -> (240,)       220 -> (220,)
    """
    widths = [w for w in VARIANT_WIDTHS if w <= source_width]
    if source_width < max(VARIANT_WIDTHS) and source_width not in widths:
        widths.append(source_width)
    return tuple(widths)


def variant_name(name, width):
    """The storage key of the copy of `name` that is `width` px wide."""
    return f"{name}-w{width}"


def can_have_variants(image):
    """True when the image is release artwork the application may write."""
    name = image.image.name or ""
    return name.startswith(WRITABLE_PREFIX)


def _encode(source, width):
    """Return the WebP bytes of `source` scaled to `width` px wide."""
    if width == source.width:
        # The copy at the original's own width (issue #150). A resize to
        # the same size would only soften it, so it is re-encoded as is.
        resized = source
    else:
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
    Write the WebP copies of one Images row and return their widths.

    The widths come from variant_widths() and the original's real width.
    That width is also put on image.source_width, in memory only, for
    mark_has_variants to store.

    Raises VariantError when the original is not under releases/ or cannot
    be opened, or whatever the storage raises, on failure. It does not
    save the row; see make_variants_and_flag.

    Safe to repeat. AWS_S3_FILE_OVERWRITE is False, so saving to a key that
    exists would land on a new, random key that no template asks for. A
    copy that exists from an earlier run is kept instead. Each key belongs
    to one original only, because an original never reuses a key.
    """
    storage = storage or image.image.storage
    name = image.image.name or ""
    if not name.startswith(WRITABLE_PREFIX):
        raise VariantError(f"{name or '(empty)'} is not under releases/")

    try:
        source = _open_source(image, storage)
    except (OSError, ValueError) as exc:
        # A missing key, or a file Pillow cannot read. PIL's
        # UnidentifiedImageError is an OSError.
        raise VariantError(f"{name} could not be opened: {exc}") from exc

    widths = variant_widths(source.width)
    for width in widths:
        key = variant_name(name, width)
        if storage.exists(key):
            continue
        content = ContentFile(_encode(source, width))
        # S3Storage reads content_type when the key gives it nothing to
        # guess from, which is always the case here.
        content.content_type = CONTENT_TYPE
        saved = storage.save(key, content)
        if saved != key:
            raise VariantError(f"{key} was stored as {saved}")
    image.source_width = source.width
    return widths


def mark_has_variants(image):
    """
    Set has_variants and source_width on the row, if it still holds the
    same image. Call it after make_variants, which reads source_width.

    A queryset update rather than save(), so Images.save does not run
    again, and filtered on the image name, so a replacement uploaded in
    the meantime is not marked with copies of its predecessor. Both
    fields go in the one update, because the srcset needs both (#150).
    """
    if image.source_width is None:
        raise VariantError(f"{image.image.name} has no source width")
    type(image).objects.filter(
        pk=image.pk, image=image.image.name
    ).update(has_variants=True, source_width=image.source_width)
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
