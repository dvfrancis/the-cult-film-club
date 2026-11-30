"""
The clean_html filter for rich text fields (issue #164).

Use it in place of |safe:

    {% load rich_text %}
    {{ review.review|clean_html }}

See the_cult_film_club/rich_text.py for what it keeps.
"""

from django import template
from django.utils.safestring import mark_safe

from the_cult_film_club.rich_text import clean_html as _clean_html

register = template.Library()


@register.filter
def clean_html(value):
    """Clean the HTML, then mark it safe so Django does not escape it."""
    if value is None:
        return ""
    return mark_safe(_clean_html(value))
