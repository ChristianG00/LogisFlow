from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('tienda', '0021_registrocalculo'),
    ]

    operations = [
        migrations.AddField(
            model_name='pagopendiente',
            name='comuna_despacho',
            field=models.CharField(blank=True, default='', max_length=80),
        ),
        migrations.AddField(
            model_name='pagopendiente',
            name='costo_courier_estimado',
            field=models.PositiveIntegerField(default=0),
        ),
        migrations.AddField(
            model_name='pagopendiente',
            name='cotizacion_courier_simulada',
            field=models.BooleanField(default=False),
        ),
        migrations.AddField(
            model_name='pedido',
            name='codigo_courier',
            field=models.CharField(blank=True, default='', editable=False, max_length=40),
        ),
        migrations.AddField(
            model_name='pedido',
            name='costo_courier_estimado',
            field=models.PositiveIntegerField(default=0, editable=False),
        ),
        migrations.AddField(
            model_name='pedido',
            name='cotizacion_courier_simulada',
            field=models.BooleanField(default=False, editable=False),
        ),
        migrations.AddField(
            model_name='pedido',
            name='courier_nombre',
            field=models.CharField(blank=True, default='', editable=False, max_length=100),
        ),
    ]
