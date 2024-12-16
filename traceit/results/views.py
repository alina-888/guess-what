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
        if request.user != game.host:
            return django.http.HttpResponseForbidden(
                "Вы не можете публиковать результаты для этой игры."
            )

        # Обновляем статус задач на "На проверке"
        tasks = game.tasks.all()
        for task in tasks:
            if not task.is_published:
                task.is_published = True
                task.save()

        return django.http.HttpResponseRedirect("/")
