"""
Write the WebP copies for every image that does not have them (issue #150).

New uploads get their copies as they are saved. This covers the rows that
were in the database before that, and any upload whose copies failed.

It also records the width of each original in Images.source_width. The
first backfill marked 7 rows with has_variants and no width, and those
rows serve no srcset until a run records it. For them it reads the
original and writes nothing, because their copies exist already.

    manage.py make_image_variants --dry-run
    manage.py make_image_variants --limit 5
    manage.py make_image_variants

Safe to run again. It only picks rows with has_variants False or no
source_width, and a copy already in storage from an interrupted run is
kept, not written twice.
"""

from django.core.management.base import BaseCommand, CommandError
from django.db.models import Q

from the_cult_film_club.apps.releases import variants
from the_cult_film_club.apps.releases.models import Images


class Command(BaseCommand):
    help = (
        "Write the WebP copies of release images that do not have them "
        "yet, record the width of each original, and mark those rows."
    )

    def add_arguments(self, parser):
        parser.add_argument(
            "--dry-run",
            action="store_true",
            help="List what would be written. Reads and writes nothing.",
        )
        parser.add_argument(
            "--limit",
            type=int,
            default=None,
            help="Process at most this many images.",
        )

    def handle(self, *args, dry_run=False, limit=None, **options):
        if limit is not None and limit < 1:
            raise CommandError("--limit must be 1 or more")

        pending = Images.objects.filter(
            Q(has_variants=False) | Q(source_width__isnull=True)
        ).order_by("pk")
        eligible = pending.filter(
            image__startswith=variants.WRITABLE_PREFIX
        )
        # The holding image under site/ and blank rows. The application
        # cannot write beside them, so they keep the original only.
        skipped = pending.count() - eligible.count()
        if limit is not None:
            eligible = eligible[:limit]

        made = failed = 0
        for image in eligible:
            name = image.image.name
            if dry_run:
                # The widths depend on the original, which a dry run does
                # not read, so it names the image only.
                self.stdout.write(
                    f"would read {name} and write its copies "
                    f"(Images {image.pk})"
                )
                made += 1
                continue
            try:
                widths = variants.make_variants(image)
            except Exception as exc:
                failed += 1
                self.stderr.write(
                    f"failed {image.image.name} (Images {image.pk}): {exc}"
                )
                continue
            variants.mark_has_variants(image)
            made += 1
            keys = [variants.variant_name(name, w) for w in widths]
            self.stdout.write(
                f"{name} is {image.source_width} px wide: "
                f"{', '.join(keys)}"
            )

        verb = "would make" if dry_run else "made"
        summary = (
            f"{verb} variants for {made}, failed {failed}, "
            f"skipped {skipped} not under {variants.WRITABLE_PREFIX}"
        )
        if failed:
            self.stdout.write(self.style.WARNING(summary))
            raise CommandError(
                f"{failed} image(s) failed. Fix the cause and run again; "
                "the rows that succeeded are already marked."
            )
        self.stdout.write(self.style.SUCCESS(summary))
