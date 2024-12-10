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

    def get(self, request, *args, **kwargs):
        # game = django.shortcuts.get_object_or_404(game.models.Game, code=kwargs["code"])
        # TODO remove me - that;s for testing
        game1 = game.models.Game(
            id=123,
            host=request.user,
            round_time=10,
            player_count=2,
        )

        game1.status = game.models.Game.GameStatus.DRAWING1

        task = game.models.Task(
            game=game1,
            artist1=request.user,
            artist2=request.user,)
        task.save()

        if game1.status == game.models.Game.GameStatus.DRAWING1:
            task = game1.tasks.get(artist1=request.user)
        elif game1.status == game.models.Game.GameStatus.DRAWING2:
            task = game1.tasks.get(artist2=request.user)
        else:
            return django.shortcuts.HttpResponseRedirect(f"/game/lobby/{game.code}/")

        context = {
            "game": game1,
            "task": task,
        }

        return django.shortcuts.render(request, self.template_name, context)

    def post(self, request, *args, **kwargs):
        game = django.shortcuts.get_object_or_404(game.models.Game, code=kwargs["code"])
        if game.status == game.models.STATUS_CHOICES.drawing1:
            task = game.tasks.get(artist1=request.user)
            task.drawing1 = request.FILES["drawing"]
            # TODO add artist1_finished
            task.save()

        elif game.status == game.models.STATUS_CHOICES.drawing2:
            task = game.tasks.get(artist2=request.user)
            task.drawing2 = request.FILES["drawing"]
            # TODO add artist2_finished
            task.save()

        return django.shortcuts.HttpResponseRedirect(f"/game/lobby/{game.code}/")
