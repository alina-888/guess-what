import django.http
import django.shortcuts
import django.views

import game.forms as game_forms

import game.models as game_models

__all__ = []


class GameSettingsView(django.views.View):
    def get(self, request):
        form = game_forms.CreateLobbyForm()
        return django.shortcuts.render(
            request,
            "game/create_lobby.html",
            {"form": form},
        )

    def post(self, request):
        form = game_forms.CreateLobbyForm(request.POST)
        if form.is_valid():
            game = game_models.Game.objects.create(
                host_name=request.user,
                round_time=form.cleaned_data["round_time"],
            )
            return django.shortcuts.HttpResponseRedirect(
                f"/game/lobby/{game.code}/",
            )

        return django.shortcuts.render(
            request,
            "game/create_lobby.html",
            {"form": form},
        )


class GameView(django.views.View):
    def get(self, request, code):
        game = django.shortcuts.get_object_or_404(game_models.Game, code=code)

        if game.status == "in_progress":
            return django.shortcuts.render(
                request,
                "game/play.html",
                {"game": game},
            )

        return django.shortcuts.HttpResponseRedirect(f"/game/lobby/{code}/")

    def post(self, request, code):
        game = django.shortcuts.get_object_or_404(game_models.Game, code=code)

        if request.user != game.host_name:
            return django.http.HttpResponseForbidden(
                "Only the host can start the game.",
            )

        game.status = "in_progress"
        game.save()

        return django.shortcuts.HttpResponseRedirect(f"/game/{code}/")


class LobbyView(django.views.View):
    def get(self, request, code):
        game = game_models.Game.objects.get(code=code)

        if not request.user.is_authenticated:
            return django.http.HttpResponseForbidden(
                "You need to log in to join the game",
            )

        if not game.players.filter(id=request.user.id).exists():
            game.players.add(request.user)

        return django.shortcuts.render(
            request,
            "game/lobby.html",
            {"game": game},
        )


def get_lobby_data(request, code):
    game = game_models.Game.objects.get(code=code)

    players_data = []
    for player in game.players.all():
        players_data.append(
            {
                "username": player.username,
            },
        )

    return django.http.JsonResponse(
        {
            "players": players_data,
            "status": game.status,
        },
    )
