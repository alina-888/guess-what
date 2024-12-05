import django.apps

__all__ = []


class UsersConfig(django.apps.AppConfig):
    verbose_name = "Users"
    default_auto_field = "django.db.models.BigAutoField"
    name = "users"
