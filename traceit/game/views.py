import django.http
import django.shortcuts
import django.views

import game.models as game_models

__all__ = []


class GameSettingsView(django.views.View):
    def get(self, request):
        return django.shortcuts.render(request, "game/settings.html")

    def post(self, request):
        host_name = request.user
        game = game_models.Game.objects.create(host_name=host_name)
        return django.shortcuts.HttpResponseRedirect(
            f"/game/lobby/{game.code}/",
        )


class GameView(django.views.View):
    def get(self, request, code):
        game = game_models.Game.objects.get(code=code)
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

    return django.http.JsonResponse({"players": players_data})
