"""
Tests for the Content-Security-Policy header and report endpoint
(issue #166).
"""

import json
import logging

from django.http import HttpResponse, JsonResponse
from django.test import RequestFactory, SimpleTestCase, TestCase
from django.test.utils import override_settings
from django.urls import reverse

from the_cult_film_club.middleware import (
    ContentSecurityPolicyMiddleware,
    serialise_csp,
)

REPORT_ONLY = "Content-Security-Policy-Report-Only"
ENFORCED = "Content-Security-Policy"


class SerialiseTests(SimpleTestCase):
    def test_directives_join_with_semicolons(self):
        self.assertEqual(
            serialise_csp({
                "default-src": ["'self'"],
                "img-src": ["'self'", "https://x.example"],
                "upgrade-insecure-requests": [],
            }),
            "default-src 'self'; img-src 'self' https://x.example; "
            "upgrade-insecure-requests",
        )


class HeaderTests(TestCase):
    def test_a_page_gets_the_enforced_header(self):
        response = self.client.get(reverse("privacy"))
        policy = response[ENFORCED]
        self.assertNotIn(REPORT_ONLY, response)
        self.assertIn("default-src 'self'", policy)
        self.assertIn("frame-src https://js.stripe.com", policy)
        self.assertIn("object-src 'none'", policy)
        self.assertIn("report-uri /csp-report/", policy)
        self.assertIn("report-to csp-endpoint", policy)
        self.assertEqual(
            response["Reporting-Endpoints"],
            'csp-endpoint="http://testserver/csp-report/"',
        )

    def test_the_policy_allows_what_the_site_loads(self):
        policy = self.client.get(reverse("privacy"))[ENFORCED]
        for source in (
            "https://www.googletagmanager.com",
            "https://media.cultfilmclub.dominicfrancis.co.uk",
            "https://api.stripe.com",
            "https://hooks.stripe.com",
        ):
            self.assertIn(source, policy)
        # No inline script or style is allowed
        self.assertNotIn("unsafe-inline", policy)
        self.assertNotIn("unsafe-eval", policy)

    def _middleware(self, response):
        return ContentSecurityPolicyMiddleware(lambda request: response)

    def test_non_html_responses_get_no_header(self):
        response = self._middleware(JsonResponse({}))(
            RequestFactory().get("/")
        )
        self.assertNotIn(REPORT_ONLY, response)
        self.assertNotIn(ENFORCED, response)

    @override_settings(CSP_REPORT_ONLY=True)
    def test_the_switch_can_go_back_to_report_only(self):
        response = self._middleware(HttpResponse("<p>x</p>"))(
            RequestFactory().get("/")
        )
        with self.settings(CSP_REPORT_ONLY=False):
            enforced = self._middleware(HttpResponse("<p>x</p>"))(
                RequestFactory().get("/")
            )
        self.assertNotIn(ENFORCED, response)
        self.assertEqual(response[REPORT_ONLY], enforced[ENFORCED])

    def test_a_view_with_its_own_policy_is_left_alone(self):
        own = HttpResponse("<p>x</p>")
        own[ENFORCED] = "default-src 'none'"
        response = self._middleware(own)(RequestFactory().get("/"))
        self.assertEqual(response[ENFORCED], "default-src 'none'")
        self.assertNotIn(REPORT_ONLY, response)


class ReportEndpointTests(TestCase):
    url = "/csp-report/"

    def post(self, payload, content_type="application/csp-report"):
        body = payload if isinstance(payload, str) else json.dumps(payload)
        with self.assertLogs("the_cult_film_club.csp", "WARNING") as logs:
            # assertLogs needs at least one record, so a marker goes first
            # and the cases that log nothing can still be tested.
            logging.getLogger("the_cult_film_club.csp").warning("{}")
            response = self.client.post(
                self.url, body, content_type=content_type
            )
        self.assertEqual(response.status_code, 204)
        return [json.loads(r.split(":", 2)[2]) for r in logs.output[1:]]

    def test_a_report_uri_report_is_logged(self):
        (entry,) = self.post({"csp-report": {
            "document-uri": "https://site.example/releases/?q=secret",
            "effective-directive": "script-src-elem",
            "blocked-uri": "https://evil.example/x.js?token=1",
            "source-file": "https://site.example/static/base.js",
            "line-number": 12,
        }})
        self.assertEqual(entry["page"], "https://site.example/releases/")
        self.assertEqual(entry["directive"], "script-src-elem")
        self.assertEqual(entry["blocked"], "https://evil.example/x.js")
        self.assertEqual(entry["line"], 12)

    def test_a_report_to_report_is_logged(self):
        (entry,) = self.post([{
            "type": "csp-violation",
            "body": {
                "documentURL": "https://site.example/",
                "effectiveDirective": "img-src",
                "blockedURL": "https://img.example/a.png",
            },
        }], content_type="application/reports+json")
        self.assertEqual(entry["directive"], "img-src")
        self.assertEqual(entry["blocked"], "https://img.example/a.png")

    def test_tokens_in_paths_are_removed(self):
        (entry,) = self.post({"csp-report": {
            "document-uri": "https://site.example/accounts/password/reset/"
                            "key/3-c1a2b3c4d5e6f7a8b9c0d1e2f3/",
            "effective-directive": "img-src",
            "blocked-uri": "inline",
        }})
        self.assertEqual(
            entry["page"],
            "https://site.example/accounts/password/reset/key/<token>/",
        )
        self.assertEqual(entry["blocked"], "inline")

    def test_a_lone_report_to_item_is_logged(self):
        # WebKit can post one report-to item without the list around it
        (entry,) = self.post({
            "type": "csp-violation",
            "body": {
                "documentURL": "https://site.example/releases/",
                "effectiveDirective": "script-src-elem",
                "blockedURL": "https://cdn.example/a.js",
            },
        }, content_type="application/reports+json")
        self.assertEqual(entry["page"], "https://site.example/releases/")
        self.assertEqual(entry["directive"], "script-src-elem")
        self.assertEqual(entry["blocked"], "https://cdn.example/a.js")

    def test_bad_input_logs_its_outline_only(self):
        (entry,) = self.post("not json")
        self.assertEqual(entry["unread"]["json"], "unparsed")
        self.assertEqual(
            entry["unread"]["content_type"], "application/csp-report"
        )

        (entry,) = self.post({"something": "https://secret.example/t"})
        self.assertEqual(
            entry["unread"], {
                "json": "object",
                "keys": ["something"],
                "content_type": "application/csp-report",
            },
        )
        self.assertNotIn("secret", json.dumps(entry))

        (entry,) = self.post([{"type": "deprecation", "body": {}}])
        self.assertEqual(entry["unread"]["json"], "array")
        self.assertEqual(entry["unread"]["types"], ["deprecation"])
        self.assertEqual(entry["unread"]["keys"], ["body", "type"])

        (entry,) = self.post("x" * 20000)
        self.assertEqual(entry["unread"], {"json": "too large"})

    def test_a_readable_report_logs_no_unread_line(self):
        entries = self.post({"csp-report": {
            "effective-directive": "img-src",
            "blocked-uri": "https://img.example/a.png",
        }})
        self.assertEqual(len(entries), 1)
        self.assertNotIn("unread", entries[0])

    def test_only_post_is_accepted(self):
        self.assertEqual(self.client.get(self.url).status_code, 405)

    def test_no_csrf_token_is_needed(self):
        from django.test import Client

        client = Client(enforce_csrf_checks=True)
        # An empty object is logged as unread; capture it to keep output clean
        with self.assertLogs("the_cult_film_club.csp", "WARNING"):
            response = client.post(
                self.url, "{}", content_type="application/csp-report"
            )
        self.assertEqual(response.status_code, 204)
