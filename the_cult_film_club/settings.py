from pathlib import Path
import os
import sys
import dj_database_url
from decimal import Decimal
from dotenv import load_dotenv

if os.path.isfile(".env"):
    load_dotenv()

SITE_ID = 1

# Debug mode (should be False in production)
DEBUG = os.environ.get('DEBUG', 'False') == 'True'

# True while `manage.py test` is running. Added with issue #112.
#
# CI runs with DEBUG off, which is right: it should exercise settings as close
# to production as possible. But SECURE_SSL_REDIRECT below answers every plain
# HTTP request with a 301, and the Django test client speaks plain HTTP, so
# with it on every single test gets a 301 where it expected a 200.
#
# Checking sys.argv is blunt but honest, and it is confined to this one line.
# The alternative was to have CI claim DEBUG=True, which would quietly switch
# the email backend and anything else keyed on it, and would let a test pass
# for reasons that do not hold in production.
TESTING = "test" in sys.argv

# Production security, gated on DEBUG the same way the email backend below is.
# Every one of these is wrong locally, where runserver speaks plain HTTP and
# enabling them would make the site unreachable.
#
# Skipped under test for the reason above. The settings themselves were
# verified against the running site when they landed in issue #109, which is
# the only place they can be checked meaningfully: they describe how the site
# sits behind nginx, and nothing about that is reproducible in a test client.
if not DEBUG and not TESTING:
    # TLS terminates at nginx on the apps box, on a Let's Encrypt certificate
    # managed by certbot. gunicorn listens on plain HTTP on 127.0.0.1:8002, so
    # every request Django sees arrives unencrypted and it judges them all
    # insecure. This is what tells it otherwise, and it has to come first:
    # without it SECURE_SSL_REDIRECT would redirect a request that is already
    # HTTPS, then redirect it again, forever, and the cookies below would
    # never be sent at all.
    #
    # Trusting a header is only safe when nothing can set it but the proxy.
    # gunicorn binds to loopback, so nothing reaches it except nginx, and
    # nginx sets X-Forwarded-Proto itself on every proxied request rather than
    # passing a client's through.
    SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")

    # nginx already answers port 80 with a 301, so this is a second line of
    # defence rather than the only one. Worth having: it stops the redirect
    # depending on a web server configuration that lives in another repository
    # and could be changed without anyone touching this one.
    SECURE_SSL_REDIRECT = True

    # The reason this issue was raised. Both default to False, so the session
    # and CSRF cookies were being sent over plain HTTP if a request ever
    # reached the site that way, on a site that authenticates people and takes
    # card payments.
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True

    # HSTS tells a browser to refuse plain HTTP for this host for this long,
    # and it is cached client-side, so a wrong value cannot be withdrawn - it
    # has to expire. It ran at 3600 from 12 August 2026, which was long enough
    # to be real and short enough that a mistake cost an hour. Nothing went
    # wrong in that time, so this is now a year.
    #
    # A year is the point at which the setting actually protects anyone. An
    # hour only covered a visitor who came back the same morning.
    SECURE_HSTS_SECONDS = 31536000

    # Covers media.cultfilmclub.dominicfrancis.co.uk, the only subdomain of
    # this host. That is CloudFront, whose viewer policy is redirect-to-https,
    # so it already refuses to serve anything over plain HTTP.
    SECURE_HSTS_INCLUDE_SUBDOMAINS = True

    # Django also asks for SECURE_HSTS_PRELOAD, and it is deliberately absent.
    #
    # The preload list is keyed on the registrable domain, so this site cannot
    # be submitted on its own: the entry would be dominicfrancis.co.uk, which
    # would force HTTPS on craftr, hi-lo, older-and-wider and everything else
    # sharing that domain. Removal from the list takes months. That is a
    # decision about the whole domain rather than about this application, and
    # it is not one to make from here.
    #
    # The max-age above used to be a second objection, because preload
    # submissions require a year and this declared an hour. That objection is
    # gone: the value now meets the threshold. The first reason stands on its
    # own and is the one that matters, so it is worth saying plainly that
    # qualifying to submit is not a reason to submit.
    #
    # Silenced rather than left as a standing warning, so that a future
    # `check --deploy` reporting something is reporting something new.
    SILENCED_SYSTEM_CHECKS = ["security.W021"]

# Email is sent through Amazon SES, which has dominicfrancis.co.uk verified
# with DKIM, so any address on the domain can send.
#
# This replaced Fastmail SMTP, which rejected every message with
# "551 5.7.1 Not authorised to send from this header address" - the From
# address was not a configured sending identity on that account. Because the
# confirmation email was previously only sent on a path that almost never ran,
# the rejection went unnoticed.
#
# No credentials are configured: django-ses uses boto3, which picks up the
# EC2 instance role. The role may only send as the address below.
DEFAULT_FROM_EMAIL = "tcfc@dominicfrancis.co.uk"
if DEBUG:
    EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
if not DEBUG:
    EMAIL_BACKEND = "django_ses.SESBackend"
    AWS_SES_REGION_NAME = "eu-west-2"
    AWS_SES_REGION_ENDPOINT = "email.eu-west-2.amazonaws.com"
    # django-ses throttles itself by calling ses:GetSendQuota before every
    # send. That action cannot be scoped to a resource, so allowing it would
    # mean granting it account-wide. This site sends a handful of messages a
    # day against a 14/second limit that SES enforces server-side regardless,
    # so the client-side throttle buys nothing worth widening IAM for.
    AWS_SES_AUTO_THROTTLE = None

# Custom user signup form for django-allauth
ACCOUNT_FORMS = {
    'login': 'the_cult_film_club.apps.account.forms.CustomLoginForm',
    'signup': 'the_cult_film_club.apps.account.forms.AccountSignupForm',
    'reset_password': (
        'the_cult_film_club.apps.account.forms.CustomResetPasswordForm'
    ),
}

# Allow login by email or username
ACCOUNT_LOGIN_METHODS = {"email", "username"}

# Fields required for signup (with * indicating required)
ACCOUNT_SIGNUP_FIELDS = [
    "email*",
    "email2*",
    "username*",
    "password1*",
    "password2*",
]

# Require email verification for new accounts
ACCOUNT_EMAIL_VERIFICATION = "mandatory"
ACCOUNT_USERNAME_MIN_LENGTH = 4

# Authentication URLs
LOGIN_URL = "/accounts/login/"
LOGIN_REDIRECT_URL = "/"

# Base directory of the project
BASE_DIR = Path(__file__).resolve().parent.parent

# Secret key for Django (should be kept secret in production)
SECRET_KEY = os.environ.get("SECRET_KEY")

# CSRF trusted origins for security. Read from the environment as a
# comma-separated list so the same code runs on Railway and on the AWS box;
# the default is the value that was previously hardcoded here, so leaving the
# variable unset keeps the existing deployment unchanged.
CSRF_TRUSTED_ORIGINS = [
    o.strip() for o in os.environ.get(
        "CSRF_TRUSTED_ORIGINS",
        "http://127.0.0.1:8000/,https://*.herokuapp.com,"
        "https://*.railway.app,https://*.vercel.app",
    ).split(",") if o.strip()
]

# Allowed hosts for this Django site, same environment-driven approach.
ALLOWED_HOSTS = [
    h.strip() for h in os.environ.get(
        "ALLOWED_HOSTS",
        "localhost,127.0.0.1,.railway.app,.vercel.app",
    ).split(",") if h.strip()
]

# Installed apps (Django, third-party, and project apps)
INSTALLED_APPS = [
    "whitenoise.runserver_nostatic",  # For static files in development
    "django.contrib.staticfiles",
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.sites",
    "django.contrib.sitemaps",
    "storages",  # For media file storage on S3
    "whitenoise",  # For static file serving in production
    "the_cult_film_club.apps.home",
    "the_cult_film_club.apps.about",
    "the_cult_film_club.apps.account",
    "the_cult_film_club.apps.cart",
    "the_cult_film_club.apps.contact",
    "the_cult_film_club.apps.newsletter",
    "the_cult_film_club.apps.releases",
    # Privacy policy, sitemap, robots.txt and the analytics context
    # processor. Added with the redesign in issue #106.
    "the_cult_film_club.apps.legal",
    "allauth",  # For authentication
    "allauth.account",
    "django_ckeditor_5",  # Rich text editor
    "crispy_forms",  # For improved form rendering
    "crispy_bootstrap5",  # Bootstrap 4 theme for crispy forms
]

# CKEditor 5 configuration for rich text editing
CKEDITOR_5_CONFIGS = {
    'default': {
        'toolbar': [
            'heading', '|', 'bold', 'italic', 'link', '|',
            'bulletedList', 'numberedList', '|', 'undo', 'redo'
        ],
        'heading': {
            'options': [
                {
                    'model': 'paragraph',
                    'title': 'Paragraph',
                    'class': 'ck-heading_paragraph'
                },
                {
                    'model': 'heading1',
                    'view': 'h1',
                    'title': 'Heading 1',
                    'class': 'ck-heading_heading1'
                },
                {
                    'model': 'heading2',
                    'view': 'h2',
                    'title': 'Heading 2',
                    'class': 'ck-heading_heading2'
                },
                {
                    'model': 'heading3',
                    'view': 'h3',
                    'title': 'Heading 3',
                    'class': 'ck-heading_heading3'
                },
            ]
        },
        'image': {
            'toolbar': ['imageTextAlternative']
        }
    },
    'extends': {
        'toolbar': [
            'heading', '|', 'bold', 'italic', 'underline', 'strikethrough',
            '|', 'bulletedList', 'numberedList', '|', 'outdent', 'indent',
            '|', 'link', 'blockQuote', '|', 'undo', 'redo'
        ],
        'heading': {
            'options': [
                {
                    'model': 'paragraph',
                    'title': 'Paragraph',
                    'class': 'ck-heading_paragraph'
                },
                {
                    'model': 'heading1',
                    'view': 'h1',
                    'title': 'Heading 1',
                    'class': 'ck-heading_heading1'
                },
                {
                    'model': 'heading2',
                    'view': 'h2',
                    'title': 'Heading 2',
                    'class': 'ck-heading_heading2'
                },
                {
                    'model': 'heading3',
                    'view': 'h3',
                    'title': 'Heading 3',
                    'class': 'ck-heading_heading3'
                },
            ]
        },
        'image': {
            'toolbar': ['imageTextAlternative']
        }
    }
}

# Use Bootstrap 5 for crispy forms
CRISPY_TEMPLATE_PACK = "bootstrap5"

# Middleware stack for request/response processing
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    # Issue #149. Next to SecurityMiddleware, which sets the other security
    # headers, and outside WhiteNoise so static files get the header too.
    "the_cult_film_club.middleware.PermissionsPolicyMiddleware",
    # Issue #166. Same place and reason as the line above.
    "the_cult_film_club.middleware.ContentSecurityPolicyMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",  # Serve static files
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    "allauth.account.middleware.AccountMiddleware",  # For allauth
]

# The Permissions-Policy header (issue #149), sent on every response by
# the_cult_film_club.middleware.PermissionsPolicyMiddleware. An empty list
# turns a feature off for this page and every frame inside it.
#
# Only features the site never uses are turned off, and only names that
# Chromium still recognises: an unknown name costs a console warning on every
# page. interest-cohort (FLoC) and browsing-topics (the Topics API) are left
# out for that reason. Both were withdrawn, and Chromium no longer lists them.
#
# payment stays on for this site and for Stripe. The checkout uses Stripe
# Elements, whose frames load from js.stripe.com and, per Stripe's CSP
# guidance, may also start on *.js.stripe.com. A wallet button such as Apple
# Pay or Google Pay inside those frames needs the Payment Request API, which
# this feature gates. Stripe's docs give no Permissions-Policy value of their
# own, so the origins mirror their frame-src list.
#
# Content-Security-Policy (issue #166), sent by
# the_cult_film_club.middleware.ContentSecurityPolicyMiddleware.
PERMISSIONS_POLICY = {
    "accelerometer": [],
    "bluetooth": [],
    "camera": [],
    "display-capture": [],
    "geolocation": [],
    "gyroscope": [],
    "hid": [],
    "magnetometer": [],
    "microphone": [],
    "midi": [],
    "payment": ["self", "https://js.stripe.com", "https://*.js.stripe.com"],
    "serial": [],
    "usb": [],
}

# Content-Security-Policy (issue #166). The policy ran in report-only mode
# from 30 November to 14 December 2026. The only reports were 5 from Chrome
# on iOS on 7 December: style-src-attr blocking "inline" on /releases/, with
# no source file. The server HTML has no style attributes, so Chrome on iOS
# adds them itself. Expect more of those; they need no change here.
#
# The policy is now enforced. The browser blocks what it does not allow, and
# still posts each violation to CSP_REPORT_URI, which logs it. If a page
# breaks after a change, set CSP_REPORT_ONLY to True to stop the blocking
# while the reports show what is missing.
#
# Where each source comes from:
#   js.stripe.com, *.js.stripe.com   Stripe.js and its Elements frames
#   hooks.stripe.com                 3D Secure challenge frames
#   api.stripe.com                   Stripe.js calls from the page
#   www.googletagmanager.com         gtag.js, loaded by consent.js after
#                                    consent (issue #111)
#   *.google-analytics.com,          GA4 collection requests and pixels
#   *.analytics.google.com
#   media.cultfilmclub...            release artwork and banners
#
# style-src has no 'unsafe-inline'. The templates carry no style attributes
# (separation of concerns), and setting element.style from a script is not
# affected. Rich text keeps no style attribute either (issue #164).
CSP_REPORT_ONLY = False
CSP_REPORT_URI = "/csp-report/"
CONTENT_SECURITY_POLICY = {
    "default-src": ["'self'"],
    "script-src": [
        "'self'",
        "https://js.stripe.com",
        "https://*.js.stripe.com",
        "https://www.googletagmanager.com",
    ],
    "style-src": ["'self'"],
    "img-src": [
        "'self'",
        "data:",
        "https://media.cultfilmclub.dominicfrancis.co.uk",
        "https://*.google-analytics.com",
        "https://*.googletagmanager.com",
        "https://*.stripe.com",
    ],
    "font-src": ["'self'"],
    "connect-src": [
        "'self'",
        "https://api.stripe.com",
        "https://*.google-analytics.com",
        "https://*.analytics.google.com",
        "https://*.googletagmanager.com",
    ],
    "frame-src": [
        "https://js.stripe.com",
        "https://*.js.stripe.com",
        "https://hooks.stripe.com",
    ],
    "form-action": ["'self'"],
    "frame-ancestors": ["'none'"],
    "base-uri": ["'self'"],
    "object-src": ["'none'"],
}

# CLOUDINARY_STORAGE used to sit here. Images moved to S3 and CloudFront in
# issue #116, craftr followed on 15 August 2026, and the shared account,
# cloud name dvzs9gve0, was deleted on 20 August. There is nothing left to
# read, and no way back: the copy command that pulled these across went
# with it, since its source no longer exists.

# Where the images live (issue #116). S3Storage reads these settings itself,
# so STORAGES below needs no OPTIONS block and the order here does not matter.
# The box gets its credentials from the instance role; nothing reads a key
# from the environment.
# Shared since issue #140, one folder per site, alongside hi-lo and
# older-and-wider. The bucket belongs to the dominic-francis repository.
AWS_STORAGE_BUCKET_NAME = os.environ.get(
    "AWS_STORAGE_BUCKET_NAME", "portfolio-dominicfrancis"
)

# The folder inside that bucket. django-storages prepends this to every key,
# for reads and writes alike, so nothing stored in the database changed: a row
# still holds releases/<id>, and the storage turns that into
# the-cult-film-club/releases/<id> on the way to S3.
#
# The other two sites get their folder from a CloudFront origin path instead,
# which leaves their addresses untouched. That cannot work here. An origin
# path rewrites reads only, and this is the one site that writes to the bucket
# while it runs, so uploads would land outside the folder and CloudFront would
# never find them. The cost is visible in the image addresses, which now carry
# the folder.
AWS_LOCATION = "the-cult-film-club"
AWS_S3_REGION_NAME = os.environ.get("AWS_S3_REGION_NAME", "eu-west-2")

# Serve through CloudFront rather than the bucket, which blocks all public
# access and would refuse every request.
AWS_S3_CUSTOM_DOMAIN = os.environ.get(
    "AWS_S3_CUSTOM_DOMAIN", "media.cultfilmclub.dominicfrancis.co.uk"
)

# Plain URLs, not presigned ones. Signed URLs expire, so they cannot be cached
# by CloudFront or a browser, and every image here is public anyway.
AWS_QUERYSTRING_AUTH = False

# Send no ACL at all. The bucket has public access fully blocked and is
# owner-enforced, so an ACL on a PUT is rejected and the upload fails.
AWS_DEFAULT_ACL = None

# Match Django's own behaviour of renaming rather than replacing. It also
# means an uploaded image always lands on a new key, so no CloudFront
# invalidation is needed to make a replacement visible.
AWS_S3_FILE_OVERWRITE = False

# Static files storage configuration (using WhiteNoise)
STORAGES = {
    "default": {
        # Images moved to S3 in issue #116. Every stored value was rewritten
        # by a data migration at the same time, because Cloudinary kept these
        # at its account root with no prefix and the new keys carry one.
        # The stored value is now the S3 key, so nothing here translates
        # between the two.
        "BACKEND": "storages.backends.s3.S3Storage",
    },
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
    },
}

# DEFAULT_FILE_STORAGE used to sit here, pointing at Cloudinary. Django 4.2
# deprecated that setting and 5.1 removed it, so on 5.2 it had no effect at
# all and STORAGES had no "default" key either - meaning uploaded media was
# nominally on FileSystemStorage the whole time. Nothing was broken, because
# CloudinaryField bypassed the storage API entirely, but the line read as
# though it were what routed media to Cloudinary. It was not. Removed rather
# than updated, and the "default" entry above is the real setting.

# Root URL configuration
ROOT_URLCONF = "the_cult_film_club.urls"

# Template configuration
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [
            os.path.join(BASE_DIR, "templates"),
            os.path.join(BASE_DIR, "templates", "allauth"),
        ],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                # required by allauth
                "django.template.context_processors.request",
                # Puts MEDIA_URL in scope, so the decorative images under
                # site/ are built from one setting rather than pasted in as
                # full URLs. Added with issue #116.
                "django.template.context_processors.media",
                "the_cult_film_club.apps.cart.contexts.purchases",
                # Puts GA_MEASUREMENT_ID in scope for base.html.
                "the_cult_film_club.apps.legal.context_processors.analytics",
            ],
            "builtins": [
                "crispy_forms.templatetags.crispy_forms_tags",
                "crispy_forms.templatetags.crispy_forms_field",
            ],
        },
    },
]

# Use session storage for Django messages
MESSAGE_STORAGE = "django.contrib.messages.storage.session.SessionStorage"

# Authentication backends (Django and allauth)
AUTHENTICATION_BACKENDS = [
    "django.contrib.auth.backends.ModelBackend",  # Django admin login
    "allauth.account.auth_backends.AuthenticationBackend",  # allauth login
]

# WSGI application entry point
WSGI_APPLICATION = "the_cult_film_club.wsgi.application"
# Database
# https://docs.djangoproject.com/en/5.1/ref/settings/#databases
# This code commented out but kept for future automated testing
#
# DATABASES = {
#     "default": {
#         "ENGINE": "django.db.backends.sqlite3",
#         "NAME": BASE_DIR / "db.sqlite3",
#     }
# }

# Use database-backed sessions
SESSION_ENGINE = "django.contrib.sessions.backends.db"

# Database configuration (using dj_database_url for parsing DATABASE_URL)
# DATABASES = {"default": dj_database_url.parse(os.environ.get("DATABASE_URL"))}
# dj_database_url turns ssl_require into OPTIONS["sslmode"] = "require", and it
# does that for whichever backend is configured, overriding any sslmode in the
# URL itself. Requiring TLS to the database is right in production, where the
# connection leaves the instance.
#
# It is wrong everywhere else, and it was blocking issue #112: a Postgres
# service container in CI has ssl off, so every connection was refused with
# "server does not support SSL, but SSL was required" before a single test
# could run. Locally the same clause is why DATABASE_URL has to use a Unix
# socket, where libpq ignores sslmode.
#
# Defaulting to True keeps production exactly as it was: nothing sets this
# variable there, so nothing changes. CI sets it to False.
DATABASE_SSL_REQUIRE = (
    os.environ.get("DATABASE_SSL_REQUIRE", "True") == "True"
)

DATABASES = {
    'default': dj_database_url.config(
        default=os.environ.get('DATABASE_URL'),
        conn_max_age=600,
        ssl_require=DATABASE_SSL_REQUIRE
    )
}

# Password validation settings
AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": (
            "django.contrib.auth.password_validation."
            "UserAttributeSimilarityValidator"
        ),
    },
    {
        "NAME": (
            "django.contrib.auth.password_validation."
            "MinimumLengthValidator"
        ),
    },
    {
        "NAME": (
            "django.contrib.auth.password_validation."
            "CommonPasswordValidator"),
    },
    {
        "NAME": (
            "django.contrib.auth.password_validation."
            "NumericPasswordValidator"
        ),
    },
]

# Localisation settings
LANGUAGE_CODE = "en-gb"
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = True

# Static files (CSS, JavaScript, Images)
STATIC_URL = "/static/"
STATICFILES_DIRS = [os.path.join(BASE_DIR, "static")]
STATIC_ROOT = os.path.join(BASE_DIR, "staticfiles")

# Media files (user uploads)
#
# Absolute, pointing at CloudFront, so templates can build an image URL from
# one setting instead of repeating the host. The four decorative images under
# site/ were pasted into templates as full Cloudinary URLs in seven places;
# they are now {{ MEDIA_URL }}site/<name>.
#
# S3Storage builds its own URLs from AWS_S3_CUSTOM_DOMAIN and never consults
# this, so the two have to agree. Keeping it absolute also means images render
# in local development, which they never did under Cloudinary.
#
# AWS_LOCATION has to be repeated here, and leaving it out was a real bug for
# the length of one deploy in issue #140. django-storages applies AWS_LOCATION
# itself, so a release cover reached the right key. Nothing applies it to this
# string. The site/ images are the only ones that use it, because they are
# pasted into templates rather than stored on a model, so all seven references
# pointed at the bucket root and would have answered 403 the moment the
# CloudFront origin moved.
MEDIA_URL = f"https://{AWS_S3_CUSTOM_DOMAIN}/{AWS_LOCATION}/"

# Unused now that uploads go to S3, and kept only because urls.py passes it to
# static(). That helper returns nothing for an absolute MEDIA_URL, so the line
# there is already a no-op.
MEDIA_ROOT = os.path.join(BASE_DIR, "assets")

# Default primary key field type
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# Custom business logic settings
FREE_DELIVERY = 100
DELIVERY_RATE = Decimal('5')

# Google Analytics 4 measurement id, in the form G-XXXXXXXXXX.
#
# This is not a secret: it appears in the page source of every page that
# loads the tag. It comes from the environment so that each environment can
# point at its own property, or at none. Left unset, it is an empty string,
# and base.html then loads no analytics code at all, which is what local
# development and the test suite want.
#
# In production the value is the SSM parameter
# /cultfilmclub/GA_MEASUREMENT_ID. fetch-app-env copies it into the
# environment file each time the service starts, so changing the property
# needs a put-parameter and a restart, with no deploy.
#
# The tag only runs after the visitor consents, through the cookie banner.
# Nothing here changes that; this setting only names the property.
#
# CONTENT_SECURITY_POLICY (issue #166) has to allow the hosts the tag uses:
# www.googletagmanager.com for the script, and the Google Analytics hosts
# under img-src and connect-src. If the tag starts to use another host,
# add it there, or the tag is blocked once the policy is enforced.
GA_MEASUREMENT_ID = os.environ.get("GA_MEASUREMENT_ID", "")

# Stripe payment settings
FREE_DELIVERY_THRESHOLD = 50
STANDARD_DELIVERY_PERCENTAGE = 10
STRIPE_CURRENCY = 'gbp'
STRIPE_PUBLIC_KEY = os.getenv('STRIPE_PUBLIC_KEY', '')
STRIPE_SECRET_KEY = os.getenv('STRIPE_SECRET_KEY', '')
STRIPE_WH_SECRET = os.getenv('STRIPE_WH_SECRET', '')

# Django's default sends 500 tracebacks to ADMINS by email and prints nothing
# when DEBUG is False. With no ADMINS set, unhandled exceptions vanished
# silently. Writing to stderr instead puts them wherever the process log goes -
# the console in development, the systemd journal in production.
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "verbose": {
            "format": "{levelname} {asctime} {name} {message}",
            "style": "{",
        },
    },
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
            "formatter": "verbose",
        },
    },
    "loggers": {
        "django.request": {
            "handlers": ["console"],
            "level": "ERROR",
            "propagate": False,
        },
        "the_cult_film_club": {
            "handlers": ["console"],
            "level": "INFO",
            "propagate": False,
        },
    },
}
