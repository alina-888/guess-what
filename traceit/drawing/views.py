import django.shortcuts
import django.views

import game.models


__all__ = []


class DrawView(django.views.generic.TemplateView):
    template_name = "drawing/drawing.html"
    # TODO populate context with game data
    # if first_phase:
    # task1
    # else
    # task2 + drawing I

    def get(self, request, code):
        curr_game = django.shortcuts.get_object_or_404(
            game.models.Game, code=code,
        )

        if curr_game.status == game.models.Game.GameStatus.DRAWING1:
            task = curr_game.tasks.get(artist1=request.user)
        elif curr_game.status == game.models.Game.GameStatus.DRAWING2:
            task = curr_game.tasks.get(artist2=request.user)
        else:
            return django.shortcuts.HttpResponseRedirect(
                f"/game/lobby/{game.code}/",
            )

        context = {
            "game": curr_game,
            "task": task,
        }

        return django.shortcuts.render(request, self.template_name, context)

    def post(self, request, code):
        curr_game = django.shortcuts.get_object_or_404(
            game.models.Game, code=code,
        )
        if curr_game.status == game.models.Game.GameStatus.DRAWING1:
            task = curr_game.tasks.get(artist1=request.user)
            task.drawing1 = request.FILES["drawing"]
            # TODO add artist1_finished
            task.save()

        elif curr_game.status == game.models.Game.GameStatus.DRAWING2:
            task = curr_game.tasks.get(artist2=request.user)
            task.drawing2 = request.FILES["drawing"]
            # TODO add artist2_finished
            task.save()

        return django.shortcuts.HttpResponseRedirect(
            f"/game/lobby/{curr_game.code}/",
        )
