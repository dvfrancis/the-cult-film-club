"""
Tests for the catalogue: release views, ratings and featured images.
"""

from decimal import Decimal

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from the_cult_film_club.apps.home.tests import head_tag
from the_cult_film_club.apps.releases.models import Images, Rating, Releases


def make_release(title="Tourist Trap", price="19.99", copies=5):
    return Releases.objects.create(
        title=title,
        release_date=timezone.now().date(),
        price=Decimal(price),
        copies_available=copies,
    )


class ReleaseViewTests(TestCase):
    def setUp(self):
        self.release = make_release()

    def test_the_catalogue_renders(self):
        self.assertEqual(self.client.get(reverse("releases")).status_code, 200)

    def test_the_catalogue_lists_a_release(self):
        response = self.client.get(reverse("releases"))
        self.assertContains(response, self.release.title)

    def test_a_release_detail_page_renders(self):
        response = self.client.get(
            reverse("release_details", args=[self.release.id])
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.release.title)

    def test_an_unknown_release_is_a_404(self):
        response = self.client.get(reverse("release_details", args=[999999]))
        self.assertEqual(response.status_code, 404)

    def test_product_management_is_refused_to_anonymous_visitors(self):
        response = self.client.get(reverse("product_management"))
        self.assertNotEqual(response.status_code, 200)

    def test_product_management_is_refused_to_ordinary_users(self):
        User.objects.create_user(
            username="member", email="m@example.com", password="pw-for-test"
        )
        self.client.login(username="member", password="pw-for-test")
        response = self.client.get(reverse("product_management"))
        self.assertNotEqual(response.status_code, 200)


class AverageRatingTests(TestCase):
    def setUp(self):
        self.release = make_release()

    def rate(self, username, score):
        user = User.objects.create_user(
            username=username,
            email=f"{username}@example.com",
            password="pw-for-test",
        )
        Rating.objects.create(user=user, title=self.release, rating=score)

    def test_a_release_with_no_ratings_has_no_average(self):
        self.assertIsNone(self.release.average_rating)

    def test_a_single_rating_is_its_own_average(self):
        self.rate("one", 4)
        self.assertEqual(self.release.average_rating, 4)

    def test_the_average_is_the_mean_of_all_ratings(self):
        self.rate("one", 5)
        self.rate("two", 3)
        self.assertEqual(self.release.average_rating, 4)

    def test_ratings_on_another_release_are_not_counted(self):
        other = make_release(title="Onibaba")
        user = User.objects.create_user(
            username="three", email="t@example.com", password="pw-for-test"
        )
        Rating.objects.create(user=user, title=other, rating=1)
        self.rate("four", 5)
        self.assertEqual(self.release.average_rating, 5)

    def test_a_user_can_only_rate_a_release_once(self):
        """
        Enforced by unique_together on the model.
        """
        from django.db import IntegrityError

        user = User.objects.create_user(
            username="dupe", email="d@example.com", password="pw-for-test"
        )
        Rating.objects.create(user=user, title=self.release, rating=3)
        with self.assertRaises(IntegrityError):
            Rating.objects.create(user=user, title=self.release, rating=5)


class FeaturedImageTests(TestCase):
    def setUp(self):
        self.release = make_release()

    def add_image(self, name, featured=False):
        return Images.objects.create(
            title=self.release,
            image=f"releases/{name}",
            is_featured=featured,
        )

    def test_a_release_with_no_images_has_no_featured_image(self):
        self.assertIsNone(self.release.featured_image)

    def test_the_featured_image_is_the_one_marked_featured(self):
        self.add_image("plain")
        featured = self.add_image("hero", featured=True)
        self.assertEqual(self.release.featured_image, featured)

    def test_marking_an_image_featured_unmarks_the_previous_one(self):
        """
        Images.save clears the flag on every other image for the release, so
        a catalogue card can never have two candidates.
        """
        first = self.add_image("first", featured=True)
        self.add_image("second", featured=True)

        first.refresh_from_db()
        self.assertFalse(first.is_featured)
        self.assertEqual(
            Images.objects.filter(
                title=self.release, is_featured=True
            ).count(),
            1,
        )

    def test_featuring_an_image_does_not_affect_another_release(self):
        other = make_release(title="Onibaba")
        other_image = Images.objects.create(
            title=other, image="releases/other", is_featured=True
        )
        self.add_image("mine", featured=True)

        other_image.refresh_from_db()
        self.assertTrue(other_image.is_featured)

    def test_an_image_defaults_to_the_holding_image(self):
        image = Images.objects.create(title=self.release)
        self.assertEqual(image.image.name, "site/holding_image")

    def test_an_image_url_is_served_from_cloudfront(self):
        image = self.add_image("hero")
        self.assertTrue(
            image.image.url.startswith("https://media.cultfilmclub")
        )


class ReleaseHeadTagTests(TestCase):
    """
    The canonical, Open Graph, title and description tags on a release
    page. Added with issue #148.
    """

    # The longest title and director pair in the catalogue at the time
    LONG_TITLE = "The Strange Color of Your Body's Tears"
    LONG_DIRECTOR = "Hélène Cattet, Bruno Forzani"

    def setUp(self):
        self.release = make_release(title=self.LONG_TITLE)
        self.release.director = self.LONG_DIRECTOR
        self.release.edition = "Collector’s"
        self.release.save()
        self.url = reverse("release_details", args=[self.release.id])

    def get(self):
        return self.client.get(self.url)

    def test_the_canonical_names_the_release_page(self):
        response = self.client.get(self.url, {"ref": "share"})
        self.assertEqual(
            head_tag(response, "rel", "canonical"),
            "http://testserver" + self.url,
        )

    def test_the_share_image_is_the_featured_image(self):
        Images.objects.create(
            title=self.release, image="releases/plain"
        )
        featured = Images.objects.create(
            title=self.release, image="releases/hero", is_featured=True
        )
        image = head_tag(self.get(), "property", "og:image")
        self.assertEqual(image, featured.image.url)
        self.assertTrue(image.startswith("https://"), image)

    def test_a_release_without_images_shares_the_default_image(self):
        image = head_tag(self.get(), "property", "og:image")
        self.assertTrue(image.startswith("https://"), image)
        self.assertTrue(
            image.endswith("site/The_Keep_Banner_resized_llxpbs"), image
        )

    def test_the_type_is_product(self):
        self.assertEqual(
            head_tag(self.get(), "property", "og:type"), "product"
        )

    def test_the_description_fits_for_the_longest_real_release(self):
        response = self.get()
        description = head_tag(response, "name", "description")
        self.assertLessEqual(len(description), 160, description)
        self.assertTrue(description.startswith(self.LONG_TITLE))
        self.assertIn(self.LONG_DIRECTOR, description)
        self.assertEqual(
            head_tag(response, "property", "og:description"), description
        )

    def test_the_description_fits_at_the_field_limits(self):
        """Title and director both at max_length still fit, whole words."""
        self.release.title = ("Night " * 17)[:100]
        self.release.director = ("Bloggs " * 15)[:100]
        self.release.save()
        description = head_tag(self.get(), "name", "description")
        self.assertLessEqual(len(description), 160, description)
        self.assertTrue(description.endswith("…"), description)
        last_word = description[:-1].split()[-1]
        self.assertIn(last_word, ("Night", "Bloggs", "by"))

    def test_the_title_puts_the_film_first(self):
        page = self.get().content.decode()
        self.assertIn(
            "<title>The Strange Color of Your Body&#x27;s Tears | "
            "The Cult Film Club</title>",
            page,
        )


class DeleteReleaseTests(TestCase):
    """
    A release that any order holds cannot be deleted (issue #144).

    Before, the delete cascaded to the order lines and the post_delete
    signal recalculated each order's total, which rewrote past orders.
    """

    def setUp(self):
        from uuid import uuid4

        from the_cult_film_club.apps.cart.models import Order, OrderLineItem

        self.staff = User.objects.create_superuser(
            "staff", "staff@example.test", "test-only-password"
        )
        self.client.force_login(self.staff)
        self.sold = make_release(title="Sold release", price="20.00")
        self.unsold = make_release(title="Unsold release")
        self.order = Order.objects.create(
            full_name="Ada Lovelace",
            email="ada@example.com",
            phone_number="01234567890",
            country="GB",
            postcode="SW1A 1AA",
            town_or_city="London",
            street_address1="1 Example Street",
            stripe_pid=f"pi_test_{uuid4().hex}",
        )
        OrderLineItem.objects.create(
            order=self.order, release=self.sold, quantity=2
        )
        self.order.refresh_from_db()
        self.total_before = self.order.total

    def delete_url(self, release):
        return reverse("delete_release", args=[release.id])

    def test_a_sold_release_is_kept_with_its_order_lines(self):
        response = self.client.post(self.delete_url(self.sold))

        self.assertRedirects(
            response, reverse("edit_release", args=[self.sold.id]),
            fetch_redirect_response=False,
        )
        self.assertTrue(Releases.objects.filter(pk=self.sold.pk).exists())
        self.assertEqual(self.order.lineitems.count(), 1)

    def test_a_refused_delete_leaves_the_order_total_unchanged(self):
        self.client.post(self.delete_url(self.sold))

        self.order.refresh_from_db()
        self.assertEqual(self.order.total, self.total_before)

    def test_the_refusal_names_the_order_count(self):
        response = self.client.post(self.delete_url(self.sold), follow=True)

        self.assertContains(response, "is in 1 order, so it cannot be")

    def test_the_confirm_page_warns_before_the_post(self):
        response = self.client.get(self.delete_url(self.sold))

        self.assertEqual(response.context["order_count"], 1)
        self.assertContains(response, "so it cannot be deleted")
        self.assertNotContains(response, "Are you sure you want to delete")

    def test_a_release_with_no_orders_is_deleted(self):
        response = self.client.post(self.delete_url(self.unsold))

        self.assertRedirects(
            response, reverse("product_management"),
            fetch_redirect_response=False,
        )
        self.assertFalse(Releases.objects.filter(pk=self.unsold.pk).exists())
