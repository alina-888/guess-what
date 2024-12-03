import django.apps

__all__ = []


class AboutConfig(django.apps.AppConfig):
    verbose_name = "About"
    default_auto_field = "django.db.models.BigAutoField"
    name = "about"
