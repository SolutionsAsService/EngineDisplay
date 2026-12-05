from django import template

register = template.Library()


@register.filter
def cc(value):
    """12345 -> '12,345' (the same grouping the browser scripts print)."""
    return f"{int(value):,}"
