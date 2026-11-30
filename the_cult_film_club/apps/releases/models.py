from django.db import models
from django.contrib.auth.models import User
from django.db.models import Avg
from django.core.validators import MaxValueValidator, MinValueValidator
from django_ckeditor_5.fields import CKEditor5Field

from the_cult_film_club.rich_text import clean_fields

from . import variants


class Releases(models.Model):
    class Meta:
        verbose_name = "Release"
        verbose_name_plural = "Releases"
    title = models.CharField(max_length=100, blank=False, null=False)
    release_date = models.DateField(blank=False, null=False)
    director = models.CharField(max_length=100, blank=True, null=True)
    description = CKEditor5Field(max_length=1000, blank=True, null=True)
    genre = models.CharField(max_length=50, blank=True, null=True)
    subgenre = models.CharField(max_length=50, blank=True, null=True)
    resolution = models.CharField(max_length=10, blank=True, null=True)
    special_features = CKEditor5Field(max_length=2000, blank=True, null=True)
    edition = models.CharField(max_length=50, blank=True, null=True)
    censor_status = models.CharField(max_length=500, blank=True, null=True)
    packaging = models.CharField(max_length=500, blank=True, null=True)
    copies_available = models.IntegerField(blank=False, null=False, default=1)
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        blank=False,
        null=False
    )

    def __str__(self):
        return f"{self.title}"

    @property
    def average_rating(self):
        return (
            Rating.objects
            .filter(title=self)
            .aggregate(avg=Avg('rating'))['avg']
        )

    @property
    def featured_image(self):
        return self.images.filter(is_featured=True).first()

    def save(self, *args, **kwargs):
        # Issue #164: rich text is cleaned before it is stored.
        clean_fields(self, "description", "special_features")
        super().save(*args, **kwargs)


class Rating(models.Model):
    class Meta:
        verbose_name = "Rating"
        verbose_name_plural = "Ratings"
        unique_together = (
            ('user', 'title'),
        )
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="ratings"
    )
    title = models.ForeignKey(
        'releases.Releases',
        on_delete=models.CASCADE,
        related_name="ratings"
    )
    rating = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        blank=False,
        null=False
    )
    review = CKEditor5Field(max_length=1500, blank=True, null=True)
    date_added = models.DateTimeField(
        auto_now_add=True,
        blank=False,
        null=False
    )

    def __str__(self):
        return (
            f"{self.user.username} rated "
            f"{self.title.title} as {self.rating}"
        )

    def save(self, *args, **kwargs):
        # Issue #164: rich text is cleaned before it is stored.
        clean_fields(self, "review")
        super().save(*args, **kwargs)


class Images(models.Model):
    class Meta:
        verbose_name = "Image"
        verbose_name_plural = "Images"
    title = models.ForeignKey(
        'releases.Releases',
        on_delete=models.CASCADE,
        related_name="images"
    )
    # Moved off Cloudinary in issue #116. upload_to has to match the prefix
    # the IAM policy in infra/media-permissions.yaml grants, or every upload
    # is denied. The default points at site/, which the application cannot
    # write, because the holding image is shared and should never be replaced
    # by an upload.
    image = models.ImageField(
        upload_to='releases/',
        default='site/holding_image',
        blank=True,
        null=False
    )
    caption = models.CharField(
        max_length=200,
        blank=True,
        null=True
    )
    date_added = models.DateTimeField(
        auto_now_add=True,
        blank=False,
        null=False
    )
    is_featured = models.BooleanField(
        verbose_name="Featured Image",
        default=False,
        blank=False,
        null=False
    )
    # True once the WebP copies of this image exist (issue #150). Templates
    # offer them in a srcset only then. See variants.py.
    #
    # db_default as well as default, so the column keeps a default in
    # PostgreSQL. Code still running from before this field, during a
    # deploy or after a rollback, inserts rows without it, and would
    # otherwise break every upload with a NOT NULL error.
    has_variants = models.BooleanField(default=False, db_default=False)
    # The pixel width of the original, read when the copies are made
    # (issue #150). It decides which copies exist and the width each one
    # claims in the srcset. Null until then, and the srcset stays off
    # while it is null, even with has_variants True.
    source_width = models.PositiveIntegerField(null=True, blank=True)

    # The image name as loaded from the database, so save() can tell when
    # the image was replaced. None on a new row, _UNKNOWN when the column
    # was deferred.
    _UNKNOWN = object()
    _stored_image_name = None

    def __str__(self):
        return f"Image for {self.title.title}"

    @classmethod
    def from_db(cls, db, field_names, values):
        instance = super().from_db(db, field_names, values)
        # The raw column value, read before FileDescriptor wraps it, so a
        # deferred column is not loaded just to remember it.
        instance._stored_image_name = instance.__dict__.get(
            "image", cls._UNKNOWN
        )
        return instance

    def save(self, *args, **kwargs):
        # If this image is being set as featured,
        # unset all others for this release
        if self.is_featured and self.title:
            Images.objects.filter(
                title=self.title,
                is_featured=True
            ).exclude(pk=self.pk).update(is_featured=False)

        # A new file is being uploaded in this save. Assigning a key as a
        # string, as the data migrations and tests do, uploads nothing, so
        # there is nothing new to copy; make_image_variants covers those.
        uploading = bool(self.image) and not self.image._committed
        loaded = self._stored_image_name not in (None, self._UNKNOWN)
        replaced = loaded and self.image.name != self._stored_image_name
        if uploading or replaced:
            # The copies and the width belong to the old image. Clear
            # them before the row is written so a page never pairs them
            # with the new one.
            self.has_variants = False
            self.source_width = None

        super().save(*args, **kwargs)
        self._stored_image_name = self.image.name

        if uploading and variants.can_have_variants(self):
            variants.make_variants_and_flag(self)
