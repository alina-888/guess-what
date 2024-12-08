import django.views

__all__ = []


class DrawView(django.views.generic.TemplateView):
    template_name = "drawing/drawing.html"
