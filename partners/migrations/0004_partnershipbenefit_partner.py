# Generated migration file

from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ('partners', '0003_partnershipbenefit_updated_at'),
    ]

    operations = [
        migrations.AddField(
            model_name='partnershipbenefit',
            name='partner',
            field=models.ForeignKey(default=1, on_delete=django.db.models.deletion.CASCADE, related_name='benefits', to='partners.partner'),
            preserve_default=False,
        ),
    ]
