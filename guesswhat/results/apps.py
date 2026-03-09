import django.apps

__all__ = []


class ResultsConfig(django.apps.AppConfig):
    verbose_name = "Results"
    default_auto_field = "django.db.models.BigAutoField"
    name = "results"
