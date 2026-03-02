import re
from django import template

register = template.Library()

@register.filter
def vision_to_num(value):
    if not value:
        return 0
    if isinstance(value, (int, float)):
        return value
    match = re.search(r'(\d+)', str(value))
    return int(match.group(1)) if match else 0