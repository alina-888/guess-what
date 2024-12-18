import django.conf
import django.http
import django.shortcuts
import django.views

import game.models as game_models


__all__ = []

from django.contrib.auth.decorators import login_required

from django.contrib.auth.mixins import LoginRequiredMixin


class DrawView(LoginRequiredMixin, django.views.generic.TemplateView):
    template_name = "drawing/drawing.html"

    def get(self, request, code):
        game = django.shortcuts.get_object_or_404(game_models.Game, code=code)
        debug = django.conf.settings.DEBUG
        if game.status == game_models.Game.GameStatus.DRAWING1:
            task = game.tasks.get(artist1=request.user)
            return django.shortcuts.render(
                request,
                self.template_name,
                {"game": game, "task": task, "debug": debug},
            )

        if game.status == game_models.Game.GameStatus.DRAWING2:
            task = game.tasks.get(artist2=request.user)
            return django.shortcuts.render(
                request,
                self.template_name,
                {"game": game, "task": task, "debug": debug},
            )

        return django.shortcuts.HttpResponseRedirect(f"/game/{game.code}/")

    def post(self, request, code):
        game = django.shortcuts.get_object_or_404(game_models.Game, code=code)
        if game.status == game_models.Game.GameStatus.DRAWING1:
            task = game.tasks.get(artist1=request.user)
            task.drawing1 = request.FILES["drawing"]
            task.artist1_finished = True
            task.save()

        if game.status == game_models.Game.GameStatus.DRAWING2:
            task = game.tasks.get(artist2=request.user)
            task.drawing2 = request.FILES["drawing"]
            task.artist2_finished = True
            task.save()

        return django.http.JsonResponse(
            {
                "data": "ok",
            },
        )

@login_required
def get_task_data(request, code):
    game = django.shortcuts.get_object_or_404(game_models.Game, code=code)

    if (
        game.status == game_models.Game.GameStatus.DRAWING1
        and not game.tasks.filter(artist1_finished=False).exists()
    ):
        game.status = game_models.Game.GameStatus.DRAWING2
        game.save()

    if (
        game.status == game_models.Game.GameStatus.DRAWING2
        and not game.tasks.filter(artist2_finished=False).exists()
    ):
        game.status = game_models.Game.GameStatus.GUESS
        game.save()

    return django.http.JsonResponse(
        {
            "game_status": game.status,
        },
    )
