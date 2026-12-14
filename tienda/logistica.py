import re
import unicodedata

# Tarifa adulta Red Movilidad vigente desde el 22 de febrero de 2026
TARIFAS_METRO = {
    'BAJA': {
        'nombre': 'Horario bajo',
        'costo': 735,
        'horario': 'Lunes a viernes: 06:00–06:59 y 20:45–23:00',
    },
    'VALLE': {
        'nombre': 'Horario valle',
        'costo': 815,
        'horario': 'Lunes a viernes: 09:00–17:59 y 20:00–20:44 · sábados, domingos y festivos',
    },
    'PUNTA': {
        'nombre': 'Horario punta',
        'costo': 895,
        'horario': 'Lunes a viernes: 07:00–08:59 y 18:00–19:59',
    },
}
TARIFAS_METRO_CHOICES = [
    (codigo, f"{datos['nombre']} · ${datos['costo']} · {datos['horario']}")
    for codigo, datos in TARIFAS_METRO.items()
]

# Entrega en Metro: Universidad de Chile a Tobalaba
TRAMO_METRO = (
    'Universidad de Chile',
    'Santa Lucía',
    'Universidad Católica',
    'Baquedano',
    'Salvador',
    'Manuel Montt',
    'Pedro de Valdivia',
    'Los Leones',
    'Tobalaba',
)

ESTACIONES_METRO = {
    f'L1_{numero:02d}': {
        'nombre': nombre,
        'linea': 'Línea 1',
    }
    for numero, nombre in enumerate(TRAMO_METRO, start=1)
}
ESTACIONES_METRO_CHOICES = [
    (
        'Línea 1 · Universidad de Chile a Tobalaba',
        [
            (
                f'L1_{numero:02d}',
                nombre,
            )
            for numero, nombre in enumerate(TRAMO_METRO, start=1)
        ],
    ),
]

# Comunas reconocidas por el cotizador académico de courier
COMUNAS_COURIER = (
    'Santiago', 'Providencia', 'Ñuñoa', 'Las Condes', 'Vitacura', 'Lo Barnechea',
    'La Reina', 'Macul', 'Peñalolén', 'La Florida', 'San Miguel', 'Estación Central',
    'Independencia', 'Recoleta', 'Quilicura', 'Pudahuel', 'Maipú', 'Cerrillos',
    'Quinta Normal', 'Renca', 'Conchalí', 'Huechuraba', 'Lo Prado', 'Cerro Navia',
    'San Joaquín', 'Pedro Aguirre Cerda', 'La Cisterna', 'El Bosque', 'La Granja',
    'San Ramón', 'La Pintana', 'Puente Alto', 'Pirque', 'San José de Maipo', 'Colina',
    'Lampa', 'Tiltil', 'Padre Hurtado', 'Talagante', 'El Monte', 'Isla de Maipo',
    'Melipilla', 'María Pinto', 'Curacaví', 'San Bernardo', 'Calera de Tango', 'Buin',
    'Paine', 'Valparaíso', 'Viña del Mar', 'Quilpué', 'Villa Alemana', 'Rancagua',
    'Machalí', 'Curicó', 'Talca', 'Chillán', 'Concepción', 'Talcahuano',
    'San Pedro de la Paz', 'Coronel', 'Los Ángeles', 'Arica', 'Iquique', 'Calama',
    'Antofagasta', 'Copiapó', 'Puerto Montt', 'Castro', 'Coyhaique', 'Punta Arenas',
    'Puerto Natales', 'Porvenir',
)


def _clave_comuna(valor):
    texto = unicodedata.normalize('NFD', str(valor or ''))
    texto = ''.join(caracter for caracter in texto if unicodedata.category(caracter) != 'Mn')
    return re.sub(r'[^A-Z]', '', texto.upper())


COMUNAS_COURIER_POR_CLAVE = {
    _clave_comuna(comuna): comuna for comuna in COMUNAS_COURIER
}


def comuna_courier_desde_direccion(direccion):
    # Obtiene la comuna desde una dirección completa escrita como calle, número y comuna
    direccion_limpia = ' '.join(str(direccion or '').split())
    if len(direccion_limpia) < 10 or not re.search(r'\d', direccion_limpia):
        raise ValueError('Ingresa calle, número y comuna para generar la cotización.')

    for segmento in reversed(re.split(r'[,;]+', direccion_limpia)):
        comuna = COMUNAS_COURIER_POR_CLAVE.get(_clave_comuna(segmento))
        if comuna:
            return comuna

    clave_direccion = _clave_comuna(direccion_limpia)
    for clave, comuna in sorted(
        COMUNAS_COURIER_POR_CLAVE.items(), key=lambda item: len(item[0]), reverse=True,
    ):
        if clave_direccion.endswith(clave):
            return comuna

    raise ValueError('Incluye una comuna atendida al final de la dirección para generar la cotización.')


def formatear_direccion_courier(direccion):
    # Uniforma la dirección para guardar calle, número y comuna en un mismo valor
    direccion_limpia = ' '.join(str(direccion or '').split())
    comuna = comuna_courier_desde_direccion(direccion_limpia)
    base = direccion_limpia[:-len(comuna)].strip(' ,;')
    return f'{base}, {comuna}', comuna

OPCIONES_ENTREGA = {
    'Retiro': {
        'nombre': 'Retiro en domicilio del vendedor',
        'costo': 0,
        'plazo': 'Disponible para coordinar tras la confirmación del pago.',
        'seguimiento': 'Coordinación y actualización por WhatsApp. Consulta el estado con tu RUT y código de seguimiento en LogisFlow.',
    },
    'Metro': {
        'nombre': 'Entrega personal en estación de Metro',
        'costo': 0,
        'tarifa': 'Pasaje Metro adulto según horario: $735 bajo · $815 valle · $895 punta',
        'plazo': '1 a 2 días hábiles tras la confirmación del pago.',
        'seguimiento': 'La vendedora coordina la estación y hora por WhatsApp; el estado también se consulta con tu RUT y código de seguimiento en LogisFlow.',
    },
    'Delivery': {
        'nombre': 'Despacho a domicilio por Starken',
        'costo': 0,
        'por_pagar': True,
        'tarifa': 'Flete estimado por pagar al recibir. No se suma a Mercado Pago.',
        'plazo': '2 a 5 días hábiles tras la confirmación del pago.',
        'seguimiento': 'La cotización se genera desde la dirección ingresada. El flete se paga al recibir el despacho y el estado se consulta con RUT y código.',
    },
}


def datos_estacion_metro(codigo):
    try:
        return ESTACIONES_METRO[codigo].copy()
    except KeyError:
        raise ValueError('La estación de Metro seleccionada no es válida.')


def datos_tarifa_metro(codigo):
    try:
        return TARIFAS_METRO[codigo].copy()
    except KeyError:
        raise ValueError('Selecciona una franja horaria de Metro válida.')


def estaciones_metro_para_checkout():
    # Datos usados por el checkout
    return {codigo: datos.copy() for codigo, datos in ESTACIONES_METRO.items()}


def tarifas_metro_para_checkout():
    return {codigo: datos.copy() for codigo, datos in TARIFAS_METRO.items()}


def informacion_entrega(tipo_entrega, estacion_metro=None, tarifa_metro=None):
    # Copia los datos de entrega para guardarlos en el pedido
    entrega = OPCIONES_ENTREGA[tipo_entrega].copy()
    if tipo_entrega == 'Metro':
        estacion = datos_estacion_metro(estacion_metro)
        tarifa = datos_tarifa_metro(tarifa_metro)
        entrega['nombre'] = f"Entrega personal en {estacion['nombre']} ({estacion['linea']})"
        entrega['costo'] = tarifa['costo']
        entrega['tarifa'] = f"{tarifa['nombre']}: ${tarifa['costo']} · {tarifa['horario']}"
        entrega['plazo'] = '1 a 2 días hábiles tras la confirmación del pago.'
        entrega['seguimiento'] = (
            f"La vendedora coordina estación y hora en {estacion['nombre']} por WhatsApp. "
            'el estado también se consulta con tu RUT y código de seguimiento en LogisFlow.'
        )
    return entrega
