from jinja2 import Environment
from django.urls import reverse
from django.templatetags.static import static

def url_reverse(view_name, *args, **kwargs):
    """Безопасная обёртка для reverse, чтобы избежать проблем с аргументами в Jinja2"""
    return reverse(view_name, args=args, kwargs=kwargs)

def environment(**options):
    env = Environment(**options)
    env.globals.update({
        'url': url_reverse,
        'static': static,
    })
    return env