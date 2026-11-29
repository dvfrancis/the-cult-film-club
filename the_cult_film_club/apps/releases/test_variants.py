"""
Tests for the WebP copies of release artwork (issue #150).

Every test here swaps S3 for Django's in-memory storage. Nothing reaches
AWS, and each test starts with an empty store.
"""

from io import BytesIO, StringIO
from unittest import mock

from django.conf import settings
from django.contrib.auth.models import User
from django.core.files.base import ContentFile
from django.core.files.storage import InMemoryStorage, default_storage
from django.core.files.uploadedfile import SimpleUploadedFile
from django.core.management import CommandError, call_command
from django.template import Context, Template, TemplateSyntaxError
from django.test import TestCase, override_settings
from django.urls import reverse
from PIL import Image

from the_cult_film_club.apps.releases import variants
from the_cult_film_club.apps.releases.models import Images
from the_cult_film_club.apps.releases.tests import make_release

IN_MEMORY = {
    **settings.STORAGES,
    "default": {"BACKEND": "django.core.files.storage.InMemoryStorage"},
}


class InMemoryStorageTestCase(TestCase):
    """
    A fresh, empty in-memory storage for every test.

    override_settings on the class would apply once for the whole class,
    so files from one test would still be there in the next. Enabling it
    in setUp makes Django rebuild default_storage each time.
    """

    def setUp(self):
        super().setUp()
        override = override_settings(STORAGES=IN_MEMORY)
        override.enable()
        self.addCleanup(override.disable)


def png_bytes(width=500, height=627, mode="RGB"):
    buffer = BytesIO()
    # Half transparent in RGBA, since an encoder may drop an alpha channel
    # that is opaque everywhere.
    colour = (255, 0, 0, 128) if mode == "RGBA" else "red"
    Image.new(mode, (width, height), colour).save(buffer, format="PNG")
    return buffer.getvalue()


def store(name, data=None):
    """Put a source image in the default storage and return its key."""
    return default_storage.save(name, ContentFile(data or png_bytes()))


def open_stored(name):
    with default_storage.open(name, "rb") as handle:
        picture = Image.open(handle)
        picture.load()
    return picture


class RecordingStorage(InMemoryStorage):
    """Notes the content type each save was given, as S3 would get it."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.content_types = {}

    def _save(self, name, content):
        self.content_types[name] = getattr(content, "content_type", None)
        return super()._save(name, content)


class MakeVariantsTests(InMemoryStorageTestCase):
    def setUp(self):
        super().setUp()
        self.release = make_release()

    def image_for(self, data=None, name="releases/cover"):
        key = store(name, data)
        return Images.objects.create(title=self.release, image=key)

    def test_the_keys_sit_beside_the_original(self):
        self.assertEqual(
            variants.variant_name("releases/abc", 240), "releases/abc-w240"
        )

    def test_each_copy_is_webp_at_its_width_with_the_aspect_kept(self):
        image = self.image_for()
        keys = variants.make_variants(image)

        self.assertEqual(keys, ["releases/cover-w240", "releases/cover-w480"])
        small, large = (open_stored(key) for key in keys)
        self.assertEqual(small.format, "WEBP")
        self.assertEqual(large.format, "WEBP")
        self.assertEqual(small.size, (240, 301))
        self.assertEqual(large.size, (480, 602))

    def test_the_copies_are_smaller_than_the_original(self):
        image = self.image_for()
        variants.make_variants(image)
        original = default_storage.size("releases/cover")
        self.assertLess(default_storage.size("releases/cover-w480"), original)

    def test_the_content_type_is_set_explicitly(self):
        """The keys have no extension, so S3 could not guess it."""
        recording = RecordingStorage()
        recording.save("releases/cover", ContentFile(png_bytes()))
        image = Images.objects.create(
            title=self.release, image="releases/cover"
        )

        variants.make_variants(image, storage=recording)

        self.assertEqual(
            recording.content_types["releases/cover-w240"], "image/webp"
        )
        self.assertEqual(
            recording.content_types["releases/cover-w480"], "image/webp"
        )

    def test_transparency_survives(self):
        image = self.image_for(png_bytes(mode="RGBA"))
        variants.make_variants(image)
        self.assertEqual(open_stored("releases/cover-w240").mode, "RGBA")

    def test_a_narrow_image_is_never_upscaled(self):
        image = self.image_for(png_bytes(width=300, height=376))
        with self.assertRaises(variants.VariantError):
            variants.make_variants(image)
        self.assertFalse(default_storage.exists("releases/cover-w480"))

    def test_nothing_is_written_beside_the_holding_image(self):
        image = Images.objects.create(title=self.release)
        self.assertFalse(variants.can_have_variants(image))
        with self.assertRaises(variants.VariantError):
            variants.make_variants(image)

    def test_a_second_run_keeps_the_existing_copies(self):
        """
        AWS_S3_FILE_OVERWRITE is False, so a save over an existing key
        would land on a random key that no template asks for.
        """
        image = self.image_for()
        variants.make_variants(image)
        with mock.patch.object(
            InMemoryStorage, "save", side_effect=AssertionError("saved")
        ):
            keys = variants.make_variants(image)
        self.assertEqual(keys, ["releases/cover-w240", "releases/cover-w480"])


class HasVariantsFlagTests(InMemoryStorageTestCase):
    def setUp(self):
        super().setUp()
        self.release = make_release()

    def upload(self, data=None, name="cover.png"):
        image = Images(
            title=self.release,
            image=SimpleUploadedFile(
                name, data or png_bytes(), content_type="image/png"
            ),
        )
        image.save()
        return image

    def test_an_image_starts_without_variants(self):
        image = Images.objects.create(
            title=self.release, image="releases/cover"
        )
        self.assertFalse(image.has_variants)

    def test_an_upload_makes_the_copies_and_sets_the_flag(self):
        image = self.upload()

        self.assertEqual(image.image.name, "releases/cover.png")
        self.assertTrue(default_storage.exists("releases/cover.png-w240"))
        self.assertTrue(default_storage.exists("releases/cover.png-w480"))
        image.refresh_from_db()
        self.assertTrue(image.has_variants)

    def test_a_failed_copy_keeps_the_upload_and_leaves_the_flag(self):
        with mock.patch.object(
            variants, "_encode", side_effect=OSError("disk full")
        ), self.assertLogs(variants.logger.name, level="ERROR") as logs:
            image = self.upload()

        self.assertIn("releases/cover.png", logs.output[0])
        self.assertTrue(Images.objects.filter(pk=image.pk).exists())
        self.assertTrue(default_storage.exists("releases/cover.png"))
        image.refresh_from_db()
        self.assertFalse(image.has_variants)

    def test_the_flag_is_set_only_when_both_copies_are_written(self):
        real_save = InMemoryStorage.save

        def fail_on_the_second(storage, name, *args, **kwargs):
            if name.endswith("-w480"):
                raise OSError("network")
            return real_save(storage, name, *args, **kwargs)

        with mock.patch.object(
            InMemoryStorage, "save", fail_on_the_second
        ), self.assertLogs(variants.logger.name, level="ERROR"):
            image = self.upload()

        self.assertTrue(default_storage.exists("releases/cover.png-w240"))
        image.refresh_from_db()
        self.assertFalse(image.has_variants)

    def test_a_narrow_upload_keeps_the_original_only(self):
        with self.assertLogs(variants.logger.name, level="ERROR"):
            image = self.upload(png_bytes(width=300, height=376))
        image.refresh_from_db()
        self.assertFalse(image.has_variants)

    def test_assigning_a_key_uploads_nothing_and_reads_nothing(self):
        """Data migrations and fixtures set the column as a string."""
        with mock.patch.object(variants, "make_variants") as make:
            Images.objects.create(title=self.release, image="releases/old")
        make.assert_not_called()

    def test_replacing_the_image_clears_the_flag(self):
        image = Images.objects.create(
            title=self.release, image="releases/old", has_variants=True
        )
        image = Images.objects.get(pk=image.pk)
        image.image = "releases/new"
        image.save()

        image.refresh_from_db()
        self.assertFalse(image.has_variants)

    def test_saving_other_fields_keeps_the_flag(self):
        image = Images.objects.create(
            title=self.release, image="releases/old", has_variants=True
        )
        image = Images.objects.get(pk=image.pk)
        image.caption = "Slipcase"
        image.save()

        image.refresh_from_db()
        self.assertTrue(image.has_variants)

    def test_the_staff_upload_page_makes_the_copies(self):
        staff = User.objects.create_superuser(
            username="staff", email="s@example.com", password="pw-for-test"
        )
        self.client.force_login(staff)
        self.client.post(
            reverse("manage_images", args=[self.release.pk]),
            {
                "image": SimpleUploadedFile(
                    "sleeve.png", png_bytes(), content_type="image/png"
                ),
                "caption": "",
            },
        )

        image = Images.objects.get(title=self.release)
        self.assertTrue(image.has_variants)
        self.assertTrue(
            default_storage.exists(f"{image.image.name}-w480")
        )


class MakeImageVariantsCommandTests(InMemoryStorageTestCase):
    def setUp(self):
        super().setUp()
        self.release = make_release()
        self.first = Images.objects.create(
            title=self.release, image=store("releases/first")
        )
        self.second = Images.objects.create(
            title=self.release, image=store("releases/second")
        )
        self.holding = Images.objects.create(title=self.release)

    def run_command(self, *args):
        out = StringIO()
        call_command("make_image_variants", *args, stdout=out, stderr=out)
        return out.getvalue()

    def flags(self):
        return dict(Images.objects.values_list("pk", "has_variants"))

    def test_a_dry_run_lists_the_keys_and_writes_nothing(self):
        output = self.run_command("--dry-run")

        self.assertIn("releases/first-w240, releases/first-w480", output)
        self.assertIn("would make variants for 2", output)
        self.assertIn("skipped 1", output)
        self.assertFalse(default_storage.exists("releases/first-w240"))
        self.assertFalse(any(self.flags().values()))

    def test_a_dry_run_reads_nothing_from_storage(self):
        with mock.patch.object(
            InMemoryStorage, "open", side_effect=AssertionError("read")
        ):
            self.run_command("--dry-run")

    def test_a_run_writes_the_copies_and_marks_the_rows(self):
        output = self.run_command()

        self.assertIn("made variants for 2, failed 0, skipped 1", output)
        self.assertTrue(default_storage.exists("releases/second-w480"))
        flags = self.flags()
        self.assertTrue(flags[self.first.pk])
        self.assertTrue(flags[self.second.pk])
        self.assertFalse(flags[self.holding.pk])

    def test_limit_caps_the_rows_processed(self):
        output = self.run_command("--limit", "1")

        self.assertIn("made variants for 1", output)
        flags = self.flags()
        self.assertTrue(flags[self.first.pk])
        self.assertFalse(flags[self.second.pk])

    def test_a_second_run_does_nothing(self):
        self.run_command()
        output = self.run_command()
        self.assertIn("made variants for 0, failed 0, skipped 1", output)

    def test_a_failure_is_reported_and_the_rest_carry_on(self):
        Images.objects.create(title=self.release, image="releases/missing")

        with self.assertRaises(CommandError):
            self.run_command()

        self.assertTrue(self.flags()[self.second.pk])
        self.assertFalse(
            Images.objects.get(image="releases/missing").has_variants
        )

    def test_limit_must_be_positive(self):
        with self.assertRaises(CommandError):
            self.run_command("--limit", "0")


class CoverSrcsetTagTests(InMemoryStorageTestCase):
    def setUp(self):
        super().setUp()
        self.release = make_release()

    def render(self, image, layout="card"):
        template = Template(
            "{% load release_images %}"
            "{% cover_srcset image layout %}"
        )
        return template.render(Context({"image": image, "layout": layout}))

    def test_nothing_is_printed_without_variants(self):
        image = Images.objects.create(
            title=self.release, image="releases/cover"
        )
        self.assertEqual(self.render(image), "")

    def test_nothing_is_printed_for_no_image(self):
        self.assertEqual(self.render(None), "")

    def test_the_copies_and_the_original_are_offered(self):
        image = Images.objects.create(
            title=self.release, image="releases/cover", has_variants=True
        )
        html = self.render(image)
        base = settings.MEDIA_URL + "releases/cover"
        self.assertIn(
            f'srcset="{base}-w240 240w, {base}-w480 480w, {base} 500w"', html
        )
        self.assertIn(
            'sizes="(max-width: 900px) calc(46vw - 30px), '
            'calc(19.3vw - 44px)"',
            html,
        )

    def test_an_unknown_layout_is_an_error(self):
        image = Images.objects.create(
            title=self.release, image="releases/cover", has_variants=True
        )
        with self.assertRaises(TemplateSyntaxError):
            self.render(image, layout="poster")


class ReleasePageSrcsetTests(InMemoryStorageTestCase):
    def setUp(self):
        super().setUp()
        self.release = make_release()
        self.url = reverse("release_details", args=[self.release.pk])

    def test_the_page_has_no_srcset_before_the_backfill(self):
        Images.objects.create(
            title=self.release, image="releases/cover", is_featured=True
        )
        response = self.client.get(self.url)
        self.assertNotContains(response, "srcset")
        self.assertNotContains(response, "-w240")

    def test_the_page_offers_the_copies_once_they_exist(self):
        Images.objects.create(
            title=self.release,
            image="releases/cover",
            is_featured=True,
            has_variants=True,
        )
        Images.objects.create(title=self.release, image="releases/back")
        response = self.client.get(self.url)

        self.assertContains(response, "releases/cover-w480 480w")
        # The gallery passes the copies to the script for the swap, and
        # leaves them off an image that has none.
        self.assertContains(response, 'data-gallery-srcset="', count=1)
        self.assertNotContains(response, "releases/back-w240")

    def test_the_catalogue_offers_the_copies(self):
        Images.objects.create(
            title=self.release,
            image="releases/cover",
            is_featured=True,
            has_variants=True,
        )
        response = self.client.get(reverse("releases"))
        self.assertContains(response, "releases/cover-w240 240w")
        self.assertContains(response, "calc(24.2vw - 48px)")


class AdminInlineTests(TestCase):
    def test_has_variants_is_read_only_in_the_image_inline(self):
        from .admin import ImageInline

        self.assertIn("has_variants", ImageInline.readonly_fields)
