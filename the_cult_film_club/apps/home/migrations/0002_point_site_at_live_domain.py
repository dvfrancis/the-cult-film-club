from django.db import migrations

LIVE_DOMAIN = "cultfilmclub.dominicfrancis.co.uk"

# The domain 0001 set when the site ran on Railway. The reverse step puts it
# back, so this migration can be unapplied cleanly.
RAILWAY_DOMAIN = "thecultfilmclub.up.railway.app"


def point_at_live_domain(apps, schema_editor):
    """
    Set Site 1 to the live domain.

    django-allauth reads this record for the domain and site name in the
    emails it sends, so verification and password reset messages still
    named the Railway address after the move to EC2. Found during the
    redesign in issue #106. The sitemap does not depend on this record.
    """
    Site = apps.get_model("sites", "Site")
    Site.objects.update_or_create(
        id=1,
        defaults={"domain": LIVE_DOMAIN, "name": "The Cult Film Club"},
    )


def point_at_railway_domain(apps, schema_editor):
    Site = apps.get_model("sites", "Site")
    Site.objects.filter(id=1).update(domain=RAILWAY_DOMAIN)


class Migration(migrations.Migration):

    dependencies = [
        ("home", "0001_create_default_site"),
    ]

    operations = [
        migrations.RunPython(point_at_live_domain, point_at_railway_domain),
    ]
