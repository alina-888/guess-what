import django.http
import django.shortcuts
import django.views

import game.forms
import game.models as game_models

__all__ = []


class CreateLobbyView(django.views.View):
    def get(self, request):
        form = game.forms.CreateLobbyForm()
        return django.shortcuts.render(
            request,
            "game/create_lobby.html",
            {"form": form},
        )

    def post(self, request):
        form = game.forms.CreateLobbyForm(request.POST)
        if form.is_valid():
            lobby = form.save(commit=False)
            lobby.host_name = request.user
            lobby.save()
            return django.shortcuts.redirect(f"/game/lobby/{lobby.code}/")

        return django.shortcuts.render(
            request,
            "game/create_lobby.html",
            {"form": form},
        )


class GameView(django.views.View):
    def get(self, request, code):
        game = game_models.Game.objects.get(uuid_code=code)
        if game.status == "Not started" and len(game.players) >= 2:
            return django.shortcuts.render(
                request,
                "game/play.html",
                {"game": game},
            )

        return django.shortcuts.HttpResponseRedirect(
            "/game/lobby/" + code + "/",
        )


class LobbyView(django.views.View):
    def get(self, request, code):
        if not request.user.is_authenticated:
            return django.http.HttpResponseForbidden(
                "You need to log in to join the game",
            )

        return django.shortcuts.render(
            request,
            "game/lobby.html",
            {"game": game},
        )


def get_lobby_data(request, code):
    game = game_models.Game.objects.get(uuid_code=code)
    players_data = []
    for player in game.players.all():
        players_data.append(
            {
                "username": player.username,
            },
        )

    return django.http.JsonResponse({"players": players_data})
