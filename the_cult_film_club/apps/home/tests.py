"""
Tests for the landing page and the error handlers.

The error page tests exist because those templates share the base template and
its context processors, so a page nobody looks at until something has already
gone wrong is exactly the page that breaks quietly.
"""

import html
import re
from decimal import Decimal

from django.conf import settings
from django.core.files.storage import default_storage
from django.template.loader import render_to_string
from django.contrib.auth.models import AnonymousUser
from django.contrib.sessions.backends.db import SessionStore
from django.template import engines
from django.test import RequestFactory, TestCase
from django.urls import reverse
from django.utils import timezone

from the_cult_film_club.apps.home.templatetags.seo import fit_description
from the_cult_film_club.apps.releases.models import Images, Releases


class HomePageTests(TestCase):
    def test_the_home_page_renders(self):
        self.assertEqual(self.client.get(reverse("home")).status_code, 200)

    def test_the_home_page_lists_a_release(self):
        Releases.objects.create(
            title="Tourist Trap",
            release_date=timezone.now().date(),
            price=Decimal("19.99"),
        )
        response = self.client.get(reverse("home"))
        self.assertContains(response, "Tourist Trap")

    def test_the_home_page_renders_with_no_releases_at_all(self):
        self.assertEqual(self.client.get(reverse("home")).status_code, 200)

    def test_release_images_are_served_from_cloudfront(self):
        release = Releases.objects.create(
            title="Tourist Trap",
            release_date=timezone.now().date(),
            price=Decimal("19.99"),
        )
        Images.objects.create(
            title=release, image="releases/hero", is_featured=True
        )
        response = self.client.get(reverse("home"))
        self.assertContains(
            response, "media.cultfilmclub.dominicfrancis.co.uk"
        )

    def test_no_cloudinary_url_survives_anywhere_on_the_page(self):
        """
        Guards the #116 migration against a regression.
        """
        response = self.client.get(reverse("home"))
        self.assertNotContains(response, "res.cloudinary.com")


class MediaUrlTests(TestCase):
    """
    Two settings build image addresses, and nothing makes them agree.

    django-storages applies AWS_LOCATION on its own, so a release cover
    reached the right key throughout issue #140. MEDIA_URL is a plain string
    that nothing applies it to, and the site/ images are pasted into templates
    rather than stored on a model, so they were the only ones that used it.
    They pointed at the bucket root for the length of one deploy and would
    have answered 403 the moment the CloudFront origin moved.
    """

    def test_media_url_carries_the_storage_folder(self):
        if not getattr(settings, "AWS_LOCATION", ""):
            self.skipTest("no folder configured")
        self.assertTrue(
            settings.MEDIA_URL.rstrip("/").endswith(
                "/" + settings.AWS_LOCATION
            ),
            "MEDIA_URL must repeat AWS_LOCATION; storage adds it itself and "
            "template references to site/ do not.",
        )

    def test_the_two_mechanisms_agree_for_one_key(self):
        """
        The same key has to produce the same address either way. A prefix
        check is not enough: the buggy MEDIA_URL was a prefix of the storage
        address, so a startswith assertion passed while the bug was live.
        """
        key = "site/holding_image"
        self.assertEqual(
            default_storage.url(key), settings.MEDIA_URL + key
        )

    def test_the_home_page_banners_point_inside_the_folder(self):
        if not getattr(settings, "AWS_LOCATION", ""):
            self.skipTest("no folder configured")
        response = self.client.get(reverse("home"))
        self.assertContains(
            response, "/%s/site/" % settings.AWS_LOCATION
        )


class ErrorPageTests(TestCase):
    def test_an_unknown_url_returns_a_404(self):
        response = self.client.get("/no-such-page-exists/")
        self.assertEqual(response.status_code, 404)

    def test_the_404_page_renders_rather_than_erroring(self):
        """
        The 404 template extends base.html, so it runs every context
        processor. If one of those raises, the error page cannot render and
        the failure becomes a 500 instead.
        """
        response = self.client.get("/no-such-page-exists/")
        self.assertContains(response, "Cult Film Club", status_code=404)


class PermissionsPolicyTests(TestCase):
    """The Permissions-Policy header from issue #149."""

    def directives(self, response):
        header = response["Permissions-Policy"]
        return dict(
            part.strip().split("=", 1) for part in header.split(",")
        )

    def test_a_normal_page_sends_the_header(self):
        response = self.client.get(reverse("home"))
        self.assertIn("Permissions-Policy", response)

    def test_an_error_page_sends_the_header(self):
        response = self.client.get("/no-such-page-exists/")
        self.assertEqual(response.status_code, 404)
        self.assertIn("Permissions-Policy", response)

    def test_payment_is_allowed_for_this_site_and_stripe(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(
            self.directives(response)["payment"],
            '(self "https://js.stripe.com" "https://*.js.stripe.com")',
        )

    def test_the_camera_is_turned_off(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(self.directives(response)["camera"], "()")

    def test_withdrawn_features_are_not_sent(self):
        """Unknown names make Chromium log a warning on every page."""
        directives = self.directives(self.client.get(reverse("home")))
        self.assertNotIn("interest-cohort", directives)
        self.assertNotIn("browsing-topics", directives)

    def test_a_header_the_view_set_is_left_alone(self):
        from django.http import HttpResponse
        from django.test import RequestFactory

        from the_cult_film_club.middleware import (
            PermissionsPolicyMiddleware,
        )

        def view(request):
            response = HttpResponse()
            response["Permissions-Policy"] = "camera=(self)"
            return response

        middleware = PermissionsPolicyMiddleware(view)
        response = middleware(RequestFactory().get("/"))
        self.assertEqual(response["Permissions-Policy"], "camera=(self)")


class SiteRecordTests(TestCase):
    """Site 1 names the live domain, which allauth puts in its emails."""

    def test_site_one_points_at_the_live_domain(self):
        from django.contrib.sites.models import Site

        self.assertEqual(
            Site.objects.get(id=1).domain,
            "cultfilmclub.dominicfrancis.co.uk",
        )


class BannerSrcsetTests(TestCase):
    """
    The banner copies are uploaded by hand (issue #150), so the page has
    to name them exactly as they were uploaded.
    """

    def test_each_banner_offers_both_copies_and_the_original(self):
        from the_cult_film_club.apps.home import views

        response = self.client.get(reverse("home"))
        for banner in [views.KEEP_BANNER, *views.SUPPORT_BANNERS]:
            url = settings.MEDIA_URL + banner["image"]
            self.assertContains(
                response,
                f'srcset="{url}-w800 800w, {url}-w1600 1600w, '
                f'{url} 2808w"',
            )

    def test_the_keep_banner_gets_its_own_sizes_over_the_feature(self):
        from the_cult_film_club.apps.home import views

        Releases.objects.create(
            pk=views.NOW_SHOWING_ID,
            title="The Keep",
            release_date=timezone.now().date(),
            price=Decimal("19.99"),
        )
        response = self.client.get(reverse("home"))
        self.assertContains(
            response,
            'sizes="(max-width: 900px) calc(95.7vw - 21px), '
            'calc(48.4vw - 63px)"',
        )

    def test_the_widths_match_the_uploaded_files(self):
        from the_cult_film_club.apps.home import views

        self.assertEqual(views.BANNER_VARIANT_WIDTHS, (800, 1600))
        self.assertEqual(views.BANNER_ORIGINAL_WIDTH, 2808)


def head_tag(response, attribute, name):
    """
    Return the value of one <meta> or <link> tag in a page, or None.

    `attribute` is the key the tag is found by ("name", "property" or
    "rel"). The value is read from content="" or, for a link, href="".
    Shared with the release tests for issue #148.
    """
    pattern = r'<(?:meta|link) %s="%s" (?:content|href)="([^"]*)"' % (
        attribute, re.escape(name)
    )
    match = re.search(pattern, response.content.decode())
    return html.unescape(match.group(1)) if match else None


class CanonicalTests(TestCase):
    """Issue #148: every page names one address for search engines."""

    def test_the_home_page_names_itself(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(
            head_tag(response, "rel", "canonical"), "http://testserver/"
        )

    def test_a_query_string_is_left_out(self):
        response = self.client.get(reverse("releases"), {"q": "keep"})
        self.assertEqual(
            head_tag(response, "rel", "canonical"),
            "http://testserver/releases/",
        )

    def test_a_secure_request_gives_an_https_address(self):
        """
        In production nginx ends TLS and SECURE_PROXY_SSL_HEADER marks the
        request secure. The test client's secure flag stands in for that.
        """
        response = self.client.get(reverse("releases"), secure=True)
        self.assertEqual(
            head_tag(response, "rel", "canonical"),
            "https://testserver/releases/",
        )

    def test_the_proxy_header_gives_an_https_address(self):
        """
        The production path: plain HTTP from nginx, with the header set.
        nginx passes the Host header on. Without one, Django falls back to
        SERVER_PORT, and the test client's port 80 would join the address.
        """
        with self.settings(
            SECURE_PROXY_SSL_HEADER=("HTTP_X_FORWARDED_PROTO", "https")
        ):
            response = self.client.get(
                reverse("releases"),
                HTTP_HOST="testserver",
                HTTP_X_FORWARDED_PROTO="https",
            )
        self.assertEqual(
            head_tag(response, "rel", "canonical"),
            "https://testserver/releases/",
        )

    def test_the_page_number_is_kept(self):
        """
        Page 2 lists other releases, so it names itself, not page 1.
        Other parameters still go.
        """
        response = self.client.get(
            reverse("releases"), {"q": "keep", "page": "2"}
        )
        self.assertEqual(
            head_tag(response, "rel", "canonical"),
            "http://testserver/releases/?page=2",
        )

    def test_page_one_and_a_bad_page_name_the_bare_path(self):
        for page in ("1", "0", "last", "2x"):
            with self.subTest(page=page):
                response = self.client.get(reverse("releases"), {"page": page})
                self.assertEqual(
                    head_tag(response, "rel", "canonical"),
                    "http://testserver/releases/",
                )

    def test_the_404_page_still_renders(self):
        response = self.client.get("/no-such-page-exists/?x=1")
        self.assertEqual(response.status_code, 404)
        self.assertEqual(
            head_tag(response, "rel", "canonical"),
            "http://testserver/no-such-page-exists/",
        )

    def test_the_500_page_renders_without_a_request(self):
        page = render_to_string("error_pages/server_error.html")
        self.assertIn("Server error", page)


class OpenGraphTests(TestCase):
    """Issue #148: a shared link shows a title, a summary and an image."""

    def setUp(self):
        self.response = self.client.get(reverse("about"))

    def test_the_site_name_and_type_are_set(self):
        self.assertEqual(
            head_tag(self.response, "property", "og:site_name"),
            "The Cult Film Club",
        )
        self.assertEqual(
            head_tag(self.response, "property", "og:type"), "website"
        )

    def test_the_title_is_set(self):
        self.assertTrue(head_tag(self.response, "property", "og:title"))

    def test_the_description_repeats_the_meta_description(self):
        description = head_tag(self.response, "name", "description")
        self.assertTrue(description)
        self.assertEqual(
            head_tag(self.response, "property", "og:description"),
            description,
        )

    def test_the_url_matches_the_canonical(self):
        self.assertEqual(
            head_tag(self.response, "property", "og:url"),
            head_tag(self.response, "rel", "canonical"),
        )

    def test_the_default_image_is_an_absolute_https_address(self):
        image = head_tag(self.response, "property", "og:image")
        self.assertTrue(image.startswith("https://"), image)
        self.assertTrue(
            image.endswith("site/The_Keep_Banner_resized_llxpbs"), image
        )

    def test_the_twitter_card_uses_the_large_image(self):
        self.assertEqual(
            head_tag(self.response, "name", "twitter:card"),
            "summary_large_image",
        )

    def test_the_home_page_title_comes_from_its_block(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(
            head_tag(response, "property", "og:title"),
            "Cult films on DVD, Blu-ray and 4K",
        )

    def test_quotes_in_a_title_cannot_break_out_of_the_attribute(self):
        """The search page title wraps the query in literal quotes."""
        response = self.client.get(reverse("releases"), {"q": 'a"<b>'})
        page = response.content.decode()
        self.assertNotIn('"<b>', page)
        self.assertIn('a&quot;&lt;b&gt;', page)
        self.assertEqual(
            head_tag(response, "property", "og:title"),
            'Search results for "a"<b>"',
        )

    def test_each_tag_appears_once(self):
        page = self.response.content.decode()
        for tag in ('name="description"', 'rel="canonical"',
                    'property="og:image"'):
            self.assertEqual(page.count(tag), 1, tag)


class FitDescriptionTests(TestCase):
    """The filter that keeps a description inside 160 characters."""

    def test_short_text_is_unchanged(self):
        self.assertEqual(
            fit_description("The Keep, 1983."), "The Keep, 1983."
        )

    def test_long_text_ends_on_a_whole_word(self):
        self.assertEqual(
            fit_description("alpha beta gamma delta", 14),
            "alpha beta…",
        )

    def test_an_entity_counts_as_one_character(self):
        # "Body&#x27;s" is six characters to a reader, not eleven
        self.assertEqual(
            fit_description("Body&#x27;s Tears", 12), "Body&#x27;s Tears"
        )


class HeadBlockNameTests(TestCase):
    """Issue #148: the head blocks must not clash with child block names."""

    def render(self, source):
        request = RequestFactory().get("/accounts/somewhere/")
        request.user = AnonymousUser()
        # The basket context processor reads the session
        request.session = SessionStore()
        return engines["django"].from_string(source).render({}, request)

    def test_a_child_title_block_leaves_the_title_tag_alone(self):
        """
        allauth's confirm-code templates fill a block named title with
        their heading. That must not replace the <title> tag.
        """
        page = self.render(
            '{% extends "base.html" %}'
            "{% block head_title %}Sign In{% endblock %}"
            "{% block content %}<h1>{% block title %}Enter Sign-In Code"
            "{% endblock %}</h1>{% endblock %}"
        )
        self.assertIn("<title>The Cult Film Club | Sign In</title>", page)

    def test_no_empty_og_description_without_a_description(self):
        page = self.render(
            '{% extends "base.html" %}'
            "{% block extra_title %}Staff{% endblock %}"
        )
        self.assertNotIn('property="og:description"', page)
        self.assertNotIn('name="description"', page)


class CoreStylesheetTests(TestCase):
    """Issue #162: one core stylesheet, built from the source files."""

    def test_site_css_matches_the_sources(self):
        """
        Fails when a source stylesheet changed and build_css was not run.
        Fix: run manage.py build_css and commit static/css/site.css.
        """
        from the_cult_film_club.apps.home.management.commands import (
            build_css,
        )

        path = build_css.css_dir() / build_css.OUTPUT
        self.assertEqual(path.read_text(encoding="utf-8"), build_css.build())

    def test_every_source_rule_reaches_site_css(self):
        from the_cult_film_club.apps.home.management.commands import (
            build_css,
        )

        built = build_css.build()
        for marker in (
            '@font-face',
            "--stock",
            ".table-wrap:focus-visible",
        ):
            self.assertIn(marker, built)
        # Comments are stripped, apart from the one generated header
        self.assertEqual(built.count("/*"), 1)

    def test_a_page_links_one_core_stylesheet(self):
        from django.templatetags.static import static

        body = self.client.get(reverse("home")).content.decode()
        self.assertIn(static("css/site.css"), body)
        for name in ("fonts", "tokens", "base", "layout", "components"):
            self.assertNotIn(static(f"css/{name}.css"), body)
