from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
        ('tienda', '0020_pagopendiente_guardar_direccion_predeterminada'),
    ]

    operations = [
        migrations.CreateModel(
            name='RegistroCalculoPrecio',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('nombre_prenda', models.CharField(max_length=100)),
                ('costo_producto', models.PositiveIntegerField()),
                ('costo_transporte', models.PositiveIntegerField(default=0)),
                ('costo_empaque', models.PositiveIntegerField(default=0)),
                ('otros_costos', models.PositiveIntegerField(default=0)),
                ('comision_pago', models.DecimalField(decimal_places=2, default=0, max_digits=5)),
                ('margen_objetivo', models.DecimalField(decimal_places=2, max_digits=7)),
                ('costos_directos', models.PositiveIntegerField()),
                ('precio_minimo', models.PositiveIntegerField()),
                ('precio_recomendado', models.PositiveIntegerField()),
                ('ganancia_neta', models.PositiveIntegerField()),
                ('creado_en', models.DateTimeField(auto_now_add=True)),
                ('creado_por', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='calculos_precio_realizados', to=settings.AUTH_USER_MODEL)),
                ('producto', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='calculos_precio', to='tienda.producto')),
            ],
            options={
                'ordering': ['-creado_en'],
            },
        ),
    ]
