from django import template

register = template.Library()

@register.filter
def startswith(text, starts):
    """Django template filter for startswith()"""
    if isinstance(text, str):
        return text.startswith(starts)
    return False
