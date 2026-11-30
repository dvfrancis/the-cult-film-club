"""
Tests for the privacy policy, the analytics context processor, the sitemap,
robots.txt and the brand icons.
"""

import json
from decimal import Decimal

from django.conf import settings
from django.contrib.staticfiles import finders
from django.templatetags.static import static
from django.test import RequestFactory, TestCase, override_settings
from django.urls import reverse
from django.utils import timezone
from PIL import Image

from the_cult_film_club.apps.releases.models import Releases

from .context_processors import analytics


class PrivacyPageTests(TestCase):
    def test_the_privacy_page_renders(self):
        response = self.client.get(reverse("privacy"))
        self.assertEqual(response.status_code, 200)

    def test_the_privacy_page_names_the_consent_cookie_and_analytics(self):
        response = self.client.get(reverse("privacy"))
        self.assertContains(response, "cfc_consent")
        self.assertContains(response, "Google Analytics")

    def test_the_privacy_page_contains_no_em_dash(self):
        response = self.client.get(reverse("privacy"))
        body = response.content.decode()
        # The whole main region, so the test does not depend on the classes
        # the policy's wrapper happens to carry.
        start = body.index("<main")
        end = body.index("</main>", start)
        self.assertNotIn("—", body[start:end])


class AnalyticsContextProcessorTests(TestCase):
    @override_settings(GA_MEASUREMENT_ID="G-TEST123")
    def test_the_measurement_id_is_exposed(self):
        request = RequestFactory().get("/")
        self.assertEqual(
            analytics(request), {"GA_MEASUREMENT_ID": "G-TEST123"}
        )

    @override_settings(GA_MEASUREMENT_ID="")
    def test_an_unset_id_is_an_empty_string(self):
        request = RequestFactory().get("/")
        self.assertEqual(analytics(request)["GA_MEASUREMENT_ID"], "")

    @override_settings(GA_MEASUREMENT_ID="G-TEST123")
    def test_the_id_reaches_a_rendered_template(self):
        response = self.client.get(reverse("privacy"))
        self.assertEqual(response.context["GA_MEASUREMENT_ID"], "G-TEST123")


class SitemapTests(TestCase):
    def setUp(self):
        self.release = Releases.objects.create(
            title="Tourist Trap",
            release_date=timezone.now().date(),
            price=Decimal("19.99"),
        )

    def test_the_sitemap_is_xml(self):
        response = self.client.get("/sitemap.xml")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "application/xml")
        self.assertContains(response, "<urlset")

    def test_the_sitemap_lists_a_release_over_https(self):
        response = self.client.get("/sitemap.xml")
        path = reverse("release_details", args=[self.release.pk])
        self.assertContains(response, "https://testserver" + path)

    def test_the_sitemap_lists_the_privacy_page(self):
        response = self.client.get("/sitemap.xml")
        self.assertContains(response, "https://testserver/privacy/")

    def test_the_sitemap_ignores_the_site_record(self):
        """
        The sitemap uses the request's host, never the Site record. The
        test database runs home.0002, so Site 1 holds the live domain, and
        a sitemap that read the record would name it.
        """
        response = self.client.get("/sitemap.xml")
        self.assertNotContains(response, "cultfilmclub.dominicfrancis.co.uk")


class RobotsTxtTests(TestCase):
    def test_robots_txt_is_plain_text(self):
        response = self.client.get("/robots.txt")
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response["Content-Type"].startswith("text/plain"))

    def test_robots_txt_points_at_the_sitemap(self):
        response = self.client.get("/robots.txt")
        self.assertContains(
            response, "Sitemap: https://testserver/sitemap.xml"
        )

    def test_robots_txt_keeps_crawlers_out_of_private_areas(self):
        response = self.client.get("/robots.txt")
        for prefix in ("/accounts/", "/account/", "/checkout/", "/admin/"):
            self.assertContains(response, "Disallow: " + prefix)


class BrandIconTests(TestCase):
    """The brand icon set from issue #153."""

    def test_favicon_ico_at_the_root_redirects_to_the_static_icon(self):
        response = self.client.get("/favicon.ico")
        self.assertRedirects(
            response,
            "/static/icons/favicon.ico",
            status_code=301,
            fetch_redirect_response=False,
        )

    def test_the_root_favicon_target_is_served(self):
        response = self.client.get("/static/icons/favicon.ico")
        self.assertEqual(response.status_code, 200)

    def test_base_html_links_every_icon_and_the_manifest(self):
        response = self.client.get(reverse("privacy"))
        for rel, name in (
            ("icon", "icons/favicon.ico"),
            ("icon", "icons/icon.svg"),
            ("apple-touch-icon", "icons/apple-touch-icon.png"),
            ("manifest", "icons/site.webmanifest"),
        ):
            self.assertContains(
                response, f'<link rel="{rel}" href="{static(name)}"'
            )
        # "any" would make Chrome prefer the .ico over the SVG.
        self.assertContains(response, 'sizes="32x32"')
        self.assertNotContains(response, 'sizes="any"')
        self.assertContains(response, 'type="image/svg+xml"')
        self.assertContains(
            response, '<meta name="theme-color" content="#17120f">'
        )

    def test_the_manifest_is_served_and_names_its_icons(self):
        response = self.client.get(static("icons/site.webmanifest"))
        self.assertEqual(response.status_code, 200)
        manifest = json.loads(b"".join(response.streaming_content))
        self.assertEqual(manifest["name"], "The Cult Film Club")
        self.assertEqual(manifest["short_name"], "Cult Film Club")
        self.assertEqual(manifest["theme_color"], "#17120f")
        self.assertEqual(manifest["background_color"], "#ece0c4")
        sizes = {icon["sizes"] for icon in manifest["icons"]}
        self.assertEqual(sizes, {"192x192", "512x512"})
        # The icon paths are relative to the manifest's own address.
        for icon in manifest["icons"]:
            self.assertIsNotNone(finders.find("icons/" + icon["src"]))

    def test_the_icon_files_have_the_promised_sizes(self):
        with Image.open(finders.find("icons/favicon.ico")) as ico:
            self.assertEqual(
                ico.info["sizes"], {(16, 16), (32, 32), (48, 48)}
            )
        for name, size in (
            ("apple-touch-icon.png", 180),
            ("icon-192.png", 192),
            ("icon-512.png", 512),
        ):
            with Image.open(finders.find("icons/" + name)) as image:
                self.assertEqual(image.size, (size, size))
                # Opaque, because iOS fills transparency with black.
                self.assertNotIn("A", image.getbands())

    def test_the_svg_icon_draws_with_paths_only(self):
        with open(finders.find("icons/icon.svg"), encoding="utf-8") as svg:
            markup = svg.read()
        # No <text>, so the icon never depends on an installed font.
        self.assertNotIn("<text", markup)
        self.assertIn("<path", markup)


class ScrollableTableTests(TestCase):
    """
    A table that scrolls sideways must take keyboard focus (issue #147).
    """

    def test_the_cookie_table_wrapper_is_a_focusable_named_region(self):
        response = self.client.get(reverse("privacy"))
        body = response.content.decode()
        start = body.index('class="table-wrap"')
        tag = body[body.rindex("<", 0, start):body.index(">", start)]
        # Each attribute on its own, so attribute order does not matter
        self.assertIn('tabindex="0"', tag)
        self.assertIn('role="region"', tag)
        self.assertIn('aria-label="Cookies used on this site"', tag)


# latin and latin-ext for each family. Director names such as Andrzej
# Żuławski and Shunya Itō need latin-ext.
FONT_FILES = (
    "league-gothic-latin.woff2",
    "league-gothic-latin-ext.woff2",
    "archivo-latin-var.woff2",
    "archivo-latin-ext-var.woff2",
)


class SelfHostedFontTests(TestCase):
    """The fonts are served from this site, not Google Fonts (issue #154)."""

    def test_no_page_asks_google_fonts(self):
        response = self.client.get(reverse("privacy"))
        self.assertNotContains(response, "fonts.googleapis.com")
        self.assertNotContains(response, "fonts.gstatic.com")

    def test_the_server_error_page_asks_no_google_fonts(self):
        path = settings.BASE_DIR / "templates/error_pages/server_error.html"
        with open(path, encoding="utf-8") as page:
            markup = page.read()
        self.assertNotIn("fonts.googleapis.com", markup)
        self.assertIn("/static/css/site.css", markup)

    def test_league_gothic_is_preloaded_with_crossorigin(self):
        response = self.client.get(reverse("privacy"))
        href = static("fonts/league-gothic-latin.woff2")
        self.assertContains(
            response,
            f'<link rel="preload" href="{href}" as="font" '
            'type="font/woff2" crossorigin>',
        )
        # fonts.css reaches the page inside site.css (issue #162)
        self.assertContains(response, static("css/site.css"))

    def test_the_font_css_names_both_families_and_files(self):
        with open(finders.find("css/fonts.css"), encoding="utf-8") as css:
            rules = css.read()
        for text in (
            'font-family: "League Gothic"',
            'font-family: "Archivo"',
            "font-weight: 400 900",
            "font-stretch: 62% 125%",
            "font-display: swap",
        ):
            self.assertIn(text, rules)
        for name in FONT_FILES:
            self.assertIn(name, rules)
            self.assertIsNotNone(finders.find("fonts/" + name))

    def test_the_font_files_are_woff2(self):
        for name in FONT_FILES:
            with open(finders.find("fonts/" + name), "rb") as font:
                self.assertEqual(font.read(4), b"wOF2")
