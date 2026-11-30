"""
Tests for the rich text cleaning from issue #164.
"""

from decimal import Decimal

from django.contrib.auth.models import User
from django.template import engines
from django.test import SimpleTestCase, TestCase
from django.urls import reverse
from django.utils import timezone

from the_cult_film_club.apps.account.models import Wishlist, WishlistItem
from the_cult_film_club.apps.contact.models import ContactUs
from the_cult_film_club.apps.releases.models import Rating, Releases
from the_cult_film_club.rich_text import clean_html

ATTACKS = (
    '<img src=x onerror="alert(1)">',
    "<script>alert(1)</script>",
    '<p onclick="alert(1)">x</p>',
    '<a href="javascript:alert(1)">x</a>',
    '<iframe src="https://example.com"></iframe>',
    '<svg onload="alert(1)"></svg>',
    '<p style="background:url(javascript:alert(1))">x</p>',
)


class CleanHtmlTests(SimpleTestCase):
    def test_each_attack_loses_its_payload(self):
        for attack in ATTACKS:
            with self.subTest(attack=attack):
                cleaned = clean_html(attack)
                for marker in (
                    "<script", "onerror", "onclick", "onload",
                    "javascript:", "<iframe", "<img", "<svg", "style=",
                ):
                    self.assertNotIn(marker, cleaned)

    def test_the_editor_formatting_is_kept(self):
        html = (
            "<h2>Extras</h2><p><strong>Bold</strong>, <em>italic</em>, "
            "<u>under</u> and <s>struck</s></p>"
            "<ul><li>One</li></ul><ol><li>Two</li></ol>"
            "<blockquote><p>Quote</p></blockquote>"
        )
        self.assertEqual(clean_html(html), html)

    def test_a_link_keeps_its_href_and_gains_rel(self):
        cleaned = clean_html('<a href="https://example.com">x</a>')
        self.assertIn('href="https://example.com"', cleaned)
        self.assertIn('rel="noopener noreferrer"', cleaned)

    def test_empty_values_pass_through(self):
        self.assertIsNone(clean_html(None))
        self.assertEqual(clean_html(""), "")

    def test_the_filter_cleans_and_marks_safe(self):
        template = engines["django"].from_string(
            "{% load rich_text %}{{ value|clean_html }}"
        )
        out = template.render({"value": "<p>ok</p><script>x()</script>"})
        self.assertEqual(out, "<p>ok</p>")
        self.assertEqual(template.render({"value": None}), "")


class ReviewTests(TestCase):
    def setUp(self):
        self.release = Releases.objects.create(
            title="Possession",
            release_date=timezone.now().date(),
            price=Decimal("19.99"),
        )
        self.user = User.objects.create_user("reviewer", password="pw-164-x")
        self.url = reverse("release_details", args=[self.release.pk])

    def test_a_posted_review_is_cleaned_before_it_is_stored(self):
        self.client.force_login(self.user)
        self.client.post(self.url, {
            "rating": 5,
            "review": '<p>Great</p><img src=x onerror="alert(1)">',
            "rating_submit": "1",
        })
        review = Rating.objects.get(user=self.user).review
        self.assertEqual(review, "<p>Great</p>")

    def test_a_row_stored_before_the_fix_is_cleaned_on_the_page(self):
        rating = Rating.objects.create(
            user=self.user, title=self.release, rating=4, review="<p>ok</p>"
        )
        # A row written before the fix, without save()
        Rating.objects.filter(pk=rating.pk).update(
            review='<p>ok</p><img src=x onerror="alert(1)">'
        )
        body = self.client.get(self.url).content.decode()
        self.assertIn("<p>ok</p>", body)
        self.assertNotIn("onerror", body)

    def test_release_text_is_cleaned_on_save_and_on_the_page(self):
        self.release.description = "<p>Plot</p><script>x()</script>"
        self.release.special_features = '<p onclick="x()">Extras</p>'
        self.release.save()
        self.release.refresh_from_db()
        self.assertEqual(self.release.description, "<p>Plot</p>")
        self.assertEqual(self.release.special_features, "<p>Extras</p>")
        body = self.client.get(self.url).content.decode()
        self.assertNotIn("<script>x()", body)


class OtherFieldTests(TestCase):
    def test_wishlist_notes_are_cleaned(self):
        user = User.objects.create_user("vault", password="pw-164-y")
        release = Releases.objects.create(
            title="Zardoz",
            release_date=timezone.now().date(),
            price=Decimal("9.99"),
        )
        wishlist = Wishlist.objects.create(user=user, name="Vault")
        item = WishlistItem.objects.create(
            wishlist=wishlist,
            title=release,
            notes='<p>Want</p><img src=x onerror="alert(1)">',
        )
        item.refresh_from_db()
        self.assertEqual(item.notes, "<p>Want</p>")

    def test_contact_messages_are_cleaned(self):
        message = ContactUs.objects.create(
            first_name="A",
            last_name="B",
            email="a@example.com",
            message="<p>Hello</p><script>x()</script>",
        )
        message.refresh_from_db()
        self.assertEqual(message.message, "<p>Hello</p>")
