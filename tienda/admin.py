from django.contrib import admin
from django.utils import timezone

from .models import Cliente, DetallePedido, PagoPendiente, Pedido, Producto, RegistroCalculoPrecio, SolicitudPrivacidad

admin.site.register(Cliente)
admin.site.register(Producto)
admin.site.register(Pedido)
admin.site.register(DetallePedido)
admin.site.register(PagoPendiente)


@admin.register(RegistroCalculoPrecio)
class RegistroCalculoPrecioAdmin(admin.ModelAdmin):
    list_display = ('nombre_prenda', 'precio_recomendado', 'ganancia_neta', 'creado_en')
    list_filter = ('creado_en',)
    search_fields = ('nombre_prenda', 'producto__nombre')


@admin.register(SolicitudPrivacidad)
class SolicitudPrivacidadAdmin(admin.ModelAdmin):
    list_display = ('id', 'cliente', 'tipo', 'estado', 'creado_en', 'resuelto_en')
    list_filter = ('tipo', 'estado')
    search_fields = ('cliente__rut', 'cliente__nombre', 'detalle')
    actions = ('marcar_en_revision', 'anonimizar_y_resolver_solicitudes')

    @admin.action(description='Marcar solicitudes seleccionadas en revisión')
    def marcar_en_revision(self, request, queryset):
        queryset.filter(respuesta='').update(estado='EN_REVISION', resuelto_en=None)

    @admin.action(description='Anonimizar cliente y resolver solicitudes de supresión')
    def anonimizar_y_resolver_solicitudes(self, request, queryset):
        resueltas = 0
        for solicitud in queryset.filter(tipo='SUPRESION').select_related('cliente'):
            if solicitud.cliente:
                solicitud.cliente.anonimizar()
            momento = timezone.now()
            solicitud.respuesta = (
                'La solicitud de supresión fue procesada. Los datos identificatorios '
                'asociados a la cuenta fueron anonimizados según correspondía.'
            )
            solicitud.estado = 'RESPONDIDA'
            solicitud.respondido_en = momento
            solicitud.resuelto_en = momento
            solicitud.save(update_fields=['respuesta', 'estado', 'respondido_en', 'resuelto_en'])
            resueltas += 1
        self.message_user(request, f'Se procesaron {resueltas} solicitudes de supresión.')
