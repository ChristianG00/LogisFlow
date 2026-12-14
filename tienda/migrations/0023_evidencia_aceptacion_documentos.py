import django.utils.timezone
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('tienda', '0022_cotizacion_courier_simulada'),
    ]

    operations = [
        migrations.AddField(
            model_name='pagopendiente',
            name='documentos_aceptados_en',
            field=models.DateTimeField(default=django.utils.timezone.now, editable=False),
        ),
        migrations.AddField(
            model_name='pagopendiente',
            name='version_despacho',
            field=models.CharField(default='2.0 · 2026-12-08', editable=False, max_length=30),
        ),
        migrations.AddField(
            model_name='pagopendiente',
            name='version_privacidad',
            field=models.CharField(default='2.0 · 2026-12-08', editable=False, max_length=30),
        ),
        migrations.AddField(
            model_name='pagopendiente',
            name='version_terminos',
            field=models.CharField(default='2.0 · 2026-12-08', editable=False, max_length=30),
        ),
    ]
