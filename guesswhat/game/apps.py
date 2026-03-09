import django.apps

__all__ = []


class GameConfig(django.apps.AppConfig):
    verbose_name = "Game"
    default_auto_field = "django.db.models.BigAutoField"
    name = "game"
