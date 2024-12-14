import django.http
import django.shortcuts
import django.views

import game.models as game_models
import game.words as words


__all__ = []


class DrawView(django.views.generic.TemplateView):
    template_name = "drawing/drawing.html"
    def get(self, request, code):
        game = django.shortcuts.get_object_or_404(game_models.Game, code=code)

        if game.status == game_models.Game.GameStatus.DRAWING1:
            task = game.tasks.get(artist1=request.user)
            return django.shortcuts.render(
                request,
                self.template_name,
                {"game": game, "task": task},
            )

        if game.status == game_models.Game.GameStatus.DRAWING2:
            task = game.tasks.get(artist2=request.user)
            #TODO: set image1 as background
            return django.shortcuts.render(
                request,
                self.template_name,
                {"game": game, "task": task},
            )

        return django.shortcuts.HttpResponseRedirect(
            f"/game/lobby/{game.code}/"
        )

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

        return  django.http.JsonResponse({
            "data": "ok",
        })



def get_task_data(request, code):
    game = django.shortcuts.get_object_or_404(game_models.Game, code=code)
    is_artists_ready = False

    if (
        game.status == game_models.Game.GameStatus.DRAWING1
            and not game.tasks.filter(artist1_finished=False).exists()
    ):
        game.status = game_models.Game.GameStatus.DRAWING2
        game.save()
        is_artists_ready = True

    if (
        game.status == game_models.Game.GameStatus.DRAWING2
        and not game.tasks.filter(artist2_finished=False).exists()
    ):
        game.status = game_models.Game.GameStatus.GUESS
        game.save()
        is_artists_ready = True


    return django.http.JsonResponse(
        {
            "is_artists_ready": is_artists_ready,
            "game_status": game.status,
        },
    )
