import django.apps

__all__ = []


class GuessConfig(django.apps.AppConfig):
    verbose_name = "Guess"
    default_auto_field = "django.db.models.BigAutoField"
    name = "guess"
