"""URL configuration for the legal app."""

from django.conf import settings
from django.urls import path
from django.views.generic import RedirectView

from . import views

urlpatterns = [
    path("privacy/", views.privacy, name="privacy"),
    path("sitemap.xml", views.sitemap, name="sitemap"),
    path("robots.txt", views.robots_txt, name="robots_txt"),
    path("csp-report/", views.csp_report, name="csp_report"),
    # Browsers and feed readers ask for /favicon.ico at the root whatever
    # the page links (issue #153). The target is the unhashed static name
    # on purpose: browsers cache a 301 for good, and a hashed name would
    # pin them to the old icon after the next redesign. WhiteNoise serves
    # the unhashed copy that collectstatic keeps beside the hashed one.
    path(
        "favicon.ico",
        RedirectView.as_view(
            url=f"{settings.STATIC_URL}icons/favicon.ico", permanent=True
        ),
        name="favicon",
    ),
]
