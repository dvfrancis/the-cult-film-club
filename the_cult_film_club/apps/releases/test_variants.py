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


class VariantWidthsTests(TestCase):
    """The copy widths come from the original's width (issue #150)."""

    def test_the_widths_for_each_source_width(self):
        cases = {
            1000: (240, 480),
            500: (240, 480),
            480: (240, 480),
            432: (240, 432),
            250: (240, 250),
            240: (240,),
            220: (220,),
        }
        for source_width, expected in cases.items():
            with self.subTest(source_width=source_width):
                self.assertEqual(
                    variants.variant_widths(source_width), expected
                )

    def test_no_width_is_wider_than_the_original(self):
        for source_width in range(1, 700, 7):
            with self.subTest(source_width=source_width):
                widths = variants.variant_widths(source_width)
                self.assertTrue(widths)
                self.assertLessEqual(max(widths), source_width)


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
        widths = variants.make_variants(image)

        self.assertEqual(widths, (240, 480))
        self.assertEqual(image.source_width, 500)
        small, large = (
            open_stored(variants.variant_name("releases/cover", w))
            for w in widths
        )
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

    def test_a_narrow_image_gets_a_copy_at_its_own_width(self):
        image = self.image_for(png_bytes(width=432, height=542))
        widths = variants.make_variants(image)

        self.assertEqual(widths, (240, 432))
        self.assertEqual(image.source_width, 432)
        native = open_stored("releases/cover-w432")
        self.assertEqual(native.format, "WEBP")
        self.assertEqual(native.size, (432, 542))
        self.assertEqual(open_stored("releases/cover-w240").size, (240, 301))
        self.assertFalse(default_storage.exists("releases/cover-w480"))

    def test_an_image_narrower_than_240_is_never_upscaled(self):
        image = self.image_for(png_bytes(width=220, height=276))
        widths = variants.make_variants(image)

        self.assertEqual(widths, (220,))
        self.assertEqual(open_stored("releases/cover-w220").size, (220, 276))
        self.assertFalse(default_storage.exists("releases/cover-w240"))

    def test_the_native_copy_is_not_resized(self):
        image = self.image_for(png_bytes(width=250, height=314))
        real_resize = Image.Image.resize
        with mock.patch.object(
            Image.Image, "resize", autospec=True, side_effect=real_resize
        ) as resize:
            variants.make_variants(image)
        sizes = [call.args[1] for call in resize.call_args_list]
        self.assertEqual(sizes, [(240, 301)])

    def test_an_unreadable_original_is_a_variant_error(self):
        image = self.image_for(b"not an image")
        with self.assertRaises(variants.VariantError):
            variants.make_variants(image)

    def test_a_missing_original_is_a_variant_error(self):
        image = Images.objects.create(
            title=self.release, image="releases/missing"
        )
        with self.assertRaises(variants.VariantError):
            variants.make_variants(image)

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
            widths = variants.make_variants(image)
        self.assertEqual(widths, (240, 480))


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
        self.assertEqual(image.source_width, 500)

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

    def test_a_narrow_upload_gets_copies_and_records_its_width(self):
        image = self.upload(png_bytes(width=250, height=314))

        self.assertTrue(default_storage.exists("releases/cover.png-w240"))
        self.assertTrue(default_storage.exists("releases/cover.png-w250"))
        self.assertFalse(default_storage.exists("releases/cover.png-w480"))
        image.refresh_from_db()
        self.assertTrue(image.has_variants)
        self.assertEqual(image.source_width, 250)

    def test_a_failed_copy_records_no_width(self):
        with mock.patch.object(
            variants, "_encode", side_effect=OSError("disk full")
        ), self.assertLogs(variants.logger.name, level="ERROR"):
            image = self.upload()
        image.refresh_from_db()
        self.assertIsNone(image.source_width)

    def test_assigning_a_key_uploads_nothing_and_reads_nothing(self):
        """Data migrations and fixtures set the column as a string."""
        with mock.patch.object(variants, "make_variants") as make:
            Images.objects.create(title=self.release, image="releases/old")
        make.assert_not_called()

    def test_replacing_the_image_clears_the_flag_and_the_width(self):
        image = Images.objects.create(
            title=self.release,
            image="releases/old",
            has_variants=True,
            source_width=500,
        )
        image = Images.objects.get(pk=image.pk)
        image.image = "releases/new"
        image.save()

        image.refresh_from_db()
        self.assertFalse(image.has_variants)
        self.assertIsNone(image.source_width)

    def test_the_flag_is_not_set_on_a_row_that_changed_image(self):
        """The filtered update skips a row replaced in the meantime."""
        image = Images.objects.create(
            title=self.release, image=store("releases/old")
        )
        variants.make_variants(image)
        Images.objects.filter(pk=image.pk).update(image="releases/new")

        variants.mark_has_variants(image)

        row = Images.objects.get(pk=image.pk)
        self.assertFalse(row.has_variants)
        self.assertIsNone(row.source_width)

    def test_saving_other_fields_keeps_the_flag(self):
        image = Images.objects.create(
            title=self.release,
            image="releases/old",
            has_variants=True,
            source_width=500,
        )
        image = Images.objects.get(pk=image.pk)
        image.caption = "Slipcase"
        image.save()

        image.refresh_from_db()
        self.assertTrue(image.has_variants)
        self.assertEqual(image.source_width, 500)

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
        # A narrow original, as most of the production catalogue is.
        self.narrow = Images.objects.create(
            title=self.release,
            image=store("releases/narrow", png_bytes(220, 276)),
        )
        self.holding = Images.objects.create(title=self.release)

    def run_command(self, *args):
        out = StringIO()
        call_command("make_image_variants", *args, stdout=out, stderr=out)
        return out.getvalue()

    def flags(self):
        return dict(Images.objects.values_list("pk", "has_variants"))

    def widths(self):
        return dict(Images.objects.values_list("pk", "source_width"))

    def test_a_dry_run_lists_the_images_and_writes_nothing(self):
        output = self.run_command("--dry-run")

        self.assertIn("would read releases/first", output)
        self.assertIn("would read releases/narrow", output)
        self.assertIn("would make variants for 3", output)
        self.assertIn("skipped 1", output)
        self.assertFalse(default_storage.exists("releases/first-w240"))
        self.assertFalse(any(self.flags().values()))
        self.assertFalse(any(self.widths().values()))

    def test_a_dry_run_reads_nothing_from_storage(self):
        with mock.patch.object(
            InMemoryStorage, "open", side_effect=AssertionError("read")
        ):
            self.run_command("--dry-run")

    def test_a_run_writes_the_copies_and_marks_the_rows(self):
        output = self.run_command()

        self.assertIn("made variants for 3, failed 0, skipped 1", output)
        self.assertIn("releases/narrow is 220 px wide", output)
        self.assertTrue(default_storage.exists("releases/second-w480"))
        self.assertTrue(default_storage.exists("releases/narrow-w220"))
        self.assertFalse(default_storage.exists("releases/narrow-w240"))
        flags = self.flags()
        self.assertTrue(flags[self.first.pk])
        self.assertTrue(flags[self.second.pk])
        self.assertTrue(flags[self.narrow.pk])
        self.assertFalse(flags[self.holding.pk])
        widths = self.widths()
        self.assertEqual(widths[self.first.pk], 500)
        self.assertEqual(widths[self.narrow.pk], 220)
        self.assertIsNone(widths[self.holding.pk])

    def test_a_flagged_row_without_a_width_gets_it_and_no_writes(self):
        """
        The first backfill marked 7 rows before source_width existed.
        Their copies are in storage, so a run reads the original, records
        its width and writes nothing.
        """
        variants.make_variants(self.first)
        Images.objects.filter(pk=self.first.pk).update(has_variants=True)
        Images.objects.exclude(pk=self.first.pk).delete()
        self.assertIsNone(Images.objects.get(pk=self.first.pk).source_width)

        with mock.patch.object(
            InMemoryStorage, "save", side_effect=AssertionError("saved")
        ):
            output = self.run_command()

        self.assertIn("made variants for 1, failed 0", output)
        row = Images.objects.get(pk=self.first.pk)
        self.assertTrue(row.has_variants)
        self.assertEqual(row.source_width, 500)

    def test_limit_caps_the_rows_processed(self):
        output = self.run_command("--limit", "1")

        self.assertIn("made variants for 1,", output)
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
        missing = Images.objects.get(image="releases/missing")
        self.assertFalse(missing.has_variants)
        self.assertIsNone(missing.source_width)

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

    def ready(self, source_width):
        return Images.objects.create(
            title=self.release,
            image="releases/cover",
            has_variants=True,
            source_width=source_width,
        )

    def test_the_copies_and_the_original_are_offered(self):
        html = self.render(self.ready(500))
        base = settings.MEDIA_URL + "releases/cover"
        self.assertIn(
            f'srcset="{base}-w240 240w, {base}-w480 480w, {base} 500w"', html
        )
        self.assertIn(
            'sizes="(max-width: 900px) calc(46vw - 30px), '
            'calc(19.3vw - 44px)"',
            html,
        )

    def test_a_432_px_original_offers_its_native_copy(self):
        html = self.render(self.ready(432))
        base = settings.MEDIA_URL + "releases/cover"
        self.assertIn(f'srcset="{base}-w240 240w, {base}-w432 432w"', html)

    def test_a_250_px_original_offers_its_native_copy(self):
        html = self.render(self.ready(250))
        base = settings.MEDIA_URL + "releases/cover"
        self.assertIn(f'srcset="{base}-w240 240w, {base}-w250 250w"', html)

    def test_a_220_px_original_offers_one_copy(self):
        html = self.render(self.ready(220))
        base = settings.MEDIA_URL + "releases/cover"
        self.assertIn(f'srcset="{base}-w220 220w"', html)
        self.assertNotIn("-w240", html)

    def test_a_flagged_row_without_a_width_prints_nothing(self):
        """The 7 rows marked before source_width existed (#150)."""
        self.assertEqual(self.render(self.ready(None)), "")

    def test_an_unknown_layout_is_an_error(self):
        image = self.ready(500)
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
            source_width=500,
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
            source_width=250,
        )
        response = self.client.get(reverse("releases"))
        self.assertContains(response, "releases/cover-w240 240w")
        self.assertContains(response, "releases/cover-w250 250w")
        self.assertContains(response, "calc(24.2vw - 48px)")


class AdminInlineTests(TestCase):
    def test_the_variant_fields_are_read_only_in_the_image_inline(self):
        from .admin import ImageInline

        self.assertIn("has_variants", ImageInline.readonly_fields)
        self.assertIn("source_width", ImageInline.readonly_fields)
