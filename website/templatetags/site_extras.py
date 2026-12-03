from django import template
from django.templatetags.static import static

register = template.Library()


@register.simple_tag
def asset_url(value):
    """Resolve uploaded media URLs or static-relative paths for <img>/<video> src."""
    if not value:
        return ''
    text = str(value).strip()
    if not text:
        return ''
    if text.startswith(('http://', 'https://', '/media/', '/static/')):
        return text
    return static(text)
