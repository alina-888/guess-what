import django.contrib.admin

import game.models

__all__ = []


@django.contrib.admin.register(game.models.Game)
class GameAdmin(django.contrib.admin.ModelAdmin):
    list_display = ("code", "host", "status", "round_time", "player_count")
    list_filter = ("status",)
    search_fields = ("code", "host__username")
    readonly_fields = ("code",)
    ordering = ("code",)
    filter_horizontal = ("players",)


@django.contrib.admin.register(game.models.Task)
class TaskAdmin(django.contrib.admin.ModelAdmin):
    list_display = (
        "game",
        "noun",
        "adjective",
    )
    search_fields = ("game__code",)
    ordering = ("game",)
    list_filter = ("game",)
    readonly_fields = ("drawing1", "drawing2")
