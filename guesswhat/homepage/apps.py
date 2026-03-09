import django.apps

__all__ = []


class HomepageConfig(django.apps.AppConfig):
    verbose_name = "Homepage"
    default_auto_field = "django.db.models.BigAutoField"
    name = "homepage"
