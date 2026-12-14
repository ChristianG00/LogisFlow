from django import template


register = template.Library()


@register.filter(name='pesos')
def pesos(valor):
    try:
        return format(int(valor), ',').replace(',', '.')
    except (TypeError, ValueError):
        return valor
