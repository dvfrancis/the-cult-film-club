"""
Tests for the privacy policy, the analytics context processor, the sitemap
and robots.txt.
"""

from decimal import Decimal

from django.test import RequestFactory, TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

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
