# Generated migration file

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('partners', '0002_partner_updated_at'),
    ]

    operations = [
        migrations.AddField(
            model_name='partnershipbenefit',
            name='updated_at',
            field=models.DateTimeField(auto_now=True, null=True),
        ),
    ]
