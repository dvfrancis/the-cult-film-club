from django.conf import settings
from django.shortcuts import render

from the_cult_film_club.apps.newsletter.forms import get_genre_choices
from the_cult_film_club.apps.releases.models import Images, Releases

# The double bill. These two releases head the home page when they exist.
# A missing one falls back to another release with a featured image, so a
# fresh or partial database still renders the page.
NOW_SHOWING_ID = 115     # The Keep
SECOND_FEATURE_ID = 99   # The Beyond

# Banner artwork lives under the site/ media prefix, which the application
# never writes. Each banner links to its release only when that release
# exists, so a missing row never raises NoReverseMatch or links to a 404.
KEEP_BANNER = {
    "release_id": NOW_SHOWING_ID,
    "title": "The Keep",
    "image": "site/The_Keep_Banner_resized_llxpbs",
    "align_left": False,
}
SUPPORT_BANNERS = [
    {
        "release_id": 156,
        "title": "Tourist Trap",
        "image": "site/TouristTrap_Banner_i6aurl",
        "align_left": False,
    },
    {
        "release_id": 157,
        "title": "The Quatermass Xperiment",
        "image": "site/Quatermass_Banner_resized_da4wqp",
        "align_left": True,
    },
]

# Smaller WebP copies of each banner (issue #150), offered in a srcset with
# the 2808 px original. They sit beside it as site/<banner key>-w800 and
# site/<banner key>-w1600. They are uploaded by hand with admin credentials,
# because the instance role cannot write site/, so the application never
# makes them itself. Upload both for a new banner before it goes live: a
# srcset entry with no file behind it shows a broken image.
BANNER_VARIANT_WIDTHS = (800, 1600)
BANNER_ORIGINAL_WIDTH = 2808

ALSO_PLAYING_COUNT = 10

# The newsletter coupon ticks this genre first, as the approved design does
DEFAULT_GENRE = "Horror"


def _with_featured_image():
    """
    Releases that have a featured image, one row each.

    A subquery, not a join plus distinct(): PostgreSQL refuses DISTINCT
    with ORDER BY RANDOM(), which the "also playing" list needs.
    """
    featured = Images.objects.filter(is_featured=True).values("title")
    return Releases.objects.filter(pk__in=featured)


def _pick(preferred_id, exclude_ids):
    """
    Return the preferred release if it exists, otherwise the first release
    with a featured image that is not already on the bill.
    """
    release = (
        Releases.objects.filter(pk=preferred_id)
        .exclude(pk__in=exclude_ids)
        .first()
    )
    if release:
        return release
    return (
        _with_featured_image()
        .exclude(pk__in=exclude_ids)
        .order_by("pk")
        .first()
    )


def _banner_srcset(image):
    """The srcset for a banner: the copies, then the original."""
    url = f"{settings.MEDIA_URL}{image}"
    candidates = [
        f"{url}-w{width} {width}w" for width in BANNER_VARIANT_WIDTHS
    ]
    candidates.append(f"{url} {BANNER_ORIGINAL_WIDTH}w")
    return ", ".join(candidates)


def _banner(banner, releases_by_id):
    """
    Attach the release (or None), the full image URL and the srcset to a
    banner.
    """
    return {
        **banner,
        "release": releases_by_id.get(banner["release_id"]),
        "url": f"{settings.MEDIA_URL}{banner['image']}",
        "srcset": _banner_srcset(banner["image"]),
    }


def index(request):
    """
    Display the home page: the double bill.

    The context holds:
        now_showing: the headline release (The Keep when present).
        second_feature: the release on the red panel (The Beyond).
        keep_banner: The Keep banner, shown over now_showing when that
            release is The Keep. Otherwise it joins the support banners.
        support_banners: banners under the second feature. Each has a
            "release" that is None when the row is missing.
        also_playing: up to ten other releases with featured images, in
            random order.
        newsletter_genres: the genre choices the newsletter form accepts.
        default_genre: the genre ticked by default on the coupon.
    """
    now_showing = _pick(NOW_SHOWING_ID, [])
    on_bill = [now_showing.pk] if now_showing else []
    second_feature = _pick(SECOND_FEATURE_ID, on_bill)
    if second_feature:
        on_bill.append(second_feature.pk)

    banner_ids = [KEEP_BANNER["release_id"]] + [
        banner["release_id"] for banner in SUPPORT_BANNERS
    ]
    releases_by_id = Releases.objects.in_bulk(banner_ids)

    keep_banner = _banner(KEEP_BANNER, releases_by_id)
    support_banners = [
        _banner(banner, releases_by_id) for banner in SUPPORT_BANNERS
    ]
    if not now_showing or now_showing.pk != KEEP_BANNER["release_id"]:
        # The Keep artwork would mislabel another film, so it moves down
        support_banners.insert(0, keep_banner)
        keep_banner = None

    also_playing = (
        _with_featured_image()
        .exclude(pk__in=on_bill)
        .order_by("?")[:ALSO_PLAYING_COUNT]
    )

    genres = sorted(value for value, _label in get_genre_choices())

    return render(request, "home/index.html", {
        "now_showing": now_showing,
        "second_feature": second_feature,
        "keep_banner": keep_banner,
        "support_banners": support_banners,
        "also_playing": also_playing,
        "newsletter_genres": genres,
        "default_genre": DEFAULT_GENRE if DEFAULT_GENRE in genres else "",
    })
