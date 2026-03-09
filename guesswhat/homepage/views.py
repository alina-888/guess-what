import django.db.models
import django.http
import django.shortcuts
import django.views
import django.views.decorators.http

import game.models as game_models

__all__ = []


class HomeView(django.views.View):
    def get(self, request):
        return django.shortcuts.render(request, "homepage/main.html")


class GalleryDetailView(django.views.View):
    def get(self, request, code):
        game = django.shortcuts.get_object_or_404(game_models.Game, code=code)
        tasks = game.tasks.all()
        return django.shortcuts.render(
            request,
            "homepage/task_detail.html",
            {"game": game, "tasks": tasks, "players": game.players.all()},
        )


class GalleryView(django.views.View):
    def get(self, request):
        published_tasks = django.db.models.Prefetch(
            "tasks",
            queryset=game_models.Task.objects.filter(is_published=True),
            to_attr="published_tasks",
        )

        games = (
            game_models.Game.objects.filter(
                tasks__is_published=True,
            )
            .distinct()
            .select_related(
                "host",
            )
            .prefetch_related(published_tasks)
        )

        game_data = [
            {"game": game, "tasks": game.published_tasks} for game in games
        ]

        return django.shortcuts.render(
            request,
            "homepage/past_games.html",
            {"game_data": game_data},
        )
