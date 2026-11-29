"""Sitemap classes for /sitemap.xml."""

from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from the_cult_film_club.apps.releases.models import Releases


class StaticViewSitemap(Sitemap):
    """The pages that exist once, named by their URL names."""

    protocol = "https"
    changefreq = "monthly"

    def items(self):
        return [
            "home",
            "releases",
            "about",
            "contact_us",
            "newsletter_signup",
            "privacy",
        ]

    def location(self, item):
        return reverse(item)


class ReleaseSitemap(Sitemap):
    """
    One entry per release detail page.

    There is no lastmod. The only date on Releases is release_date, which is
    when the film came out, not when the page last changed. A wrong lastmod
    is worse than none, because search engines learn to ignore a site whose
    dates do not match its content.
    """

    protocol = "https"
    changefreq = "weekly"

    def items(self):
        # Ordered so pagination is stable; Django warns on an unordered
        # queryset.
        return Releases.objects.order_by("pk")

    def location(self, obj):
        return reverse("release_details", args=[obj.pk])


SITEMAPS = {
    "static": StaticViewSitemap,
    "releases": ReleaseSitemap,
}
