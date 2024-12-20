import django.contrib.admin

import guess.models

__all__ = []


@django.contrib.admin.register(guess.models.Guess)
class GuessAdmin(django.contrib.admin.ModelAdmin):
    list_display = ("game", "task", "author", "text")
    search_fields = (
        "game__code",
        "task__noun",
        "task__adjective",
        "author__username",
    )
    ordering = ("game", "task", "author")
    list_filter = ("game", "task", "author")


@django.contrib.admin.register(guess.models.Vote)
class VoteAdmin(django.contrib.admin.ModelAdmin):
    list_display = ("game", "task", "voter", "is_finished", "guess")
    search_fields = (
        "game__code",
        "task__noun",
        "task__adjective",
        "voter__username",
        "guess__text",
    )
    ordering = ("game", "task", "voter", "is_finished", "guess")
    list_filter = ("game", "task", "voter", "is_finished", "guess")
