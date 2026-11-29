"""Template context processors for the legal app."""

from django.conf import settings


def analytics(request):
    """
    Expose the Google Analytics measurement id to every template.

    An empty string means no id is configured, and base.html should then
    load no analytics code at all. The consent banner decides whether the
    tag runs once it has loaded; this only says which property to use.
    """
    return {"GA_MEASUREMENT_ID": settings.GA_MEASUREMENT_ID}
