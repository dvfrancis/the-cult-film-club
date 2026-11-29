"""
App configuration for the 'legal' app.

Holds the privacy policy, the sitemap, robots.txt and the analytics context
processor. None of it has models, so the app has no migrations.
"""

from django.apps import AppConfig


class LegalConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "the_cult_film_club.apps.legal"
    verbose_name = "Legal"
