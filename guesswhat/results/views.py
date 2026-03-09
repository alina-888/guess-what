import django.db.models
import django.http
import django.shortcuts
import django.views

import game.models as game_models
import guess.models as guess_models

__all__ = []


class ResultsView(django.views.generic.TemplateView):
    template_name = "results/results.html"

    def get(self, request, code):
        game = django.shortcuts.get_object_or_404(game_models.Game, code=code)
        guesses = []
        tasks = game.tasks.all()
        for task in tasks:
            guess = (
                guess_models.Guess.objects.filter(game=game, task=task)
                .annotate(vote_count=django.db.models.Count("votes"))
                .order_by("-vote_count")
                .first()
            )
            guesses.append(guess)

        return django.shortcuts.render(
            request,
            self.template_name,
            {"game": game, "tasks": tasks, "guesses": guesses},
        )

    def post(self, request, code):
        game = django.shortcuts.get_object_or_404(game_models.Game, code=code)
        if request.user != game.host:
            return django.http.HttpResponseForbidden(
                "You cannot publish results for this game",
            )

        tasks = game.tasks.all()
        for task in tasks:
            if not task.is_published:
                task.is_published = True
                task.save()

        return django.http.HttpResponseRedirect("/")
