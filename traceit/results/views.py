import django.http
import django.shortcuts
import django.views

import game.models as game_models

# Create your views here.
class ResultsView(django.views.generic.TemplateView):
    template_name = "results/results.html"

    def get(self, request, code):
        game = django.shortcuts.get_object_or_404(game_models.Game, code=code)
        tasks = game.tasks.all()
        return django.shortcuts.render(
            request,
            self.template_name,
            {"game": game, "tasks": tasks},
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

        return django.http.JsonResponse(
            {
                "data": "ok",
            },
        )
