import json

import django.contrib.auth
import django.http
import django.shortcuts
import django.utils.decorators
import django.views
import django.views.decorators.csrf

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
                host=django.contrib.auth.get_user(request),
                round_time=form.cleaned_data["round_time"],
                player_count=form.cleaned_data["player_count"],
            )
            return django.shortcuts.HttpResponseRedirect(
                f"/game/lobby/{game.code}/",
            )

        return django.shortcuts.render(
            request,
            "game/create_lobby.html",
            {"form": form},
        )


class GameLobbyView(django.views.View):
    def get(self, request, code):
        game = django.shortcuts.get_object_or_404(game_models.Game, code=code)

        if (
            game.status
            == game_models.Game.GameStatus.DRAWING1
            # and game.players.count() == game.player_count
        ):
            return django.shortcuts.render(
                request,
                "game/play.html",
                {"game": game},
            )

        return django.shortcuts.HttpResponseRedirect(f"/game/lobby/{code}/")

    def post(self, request, code):
        game = django.shortcuts.get_object_or_404(game_models.Game, code=code)

        if request.user != game.host:
            return django.http.HttpResponseForbidden(
                "Only the host can start the game.",
            )

        #TODO generate tasks
        game.status = game_models.Game.GameStatus.DRAWING1

        game.save()

        return django.shortcuts.HttpResponseRedirect(f"/drawing/{code}")


class LobbyView(django.views.View):
    def get(self, request, code):
        game = django.shortcuts.get_object_or_404(game_models.Game, code=code)

        if not request.user.is_authenticated:
            return django.http.HttpResponseForbidden(
                "You need to log in to join the game",
            )

        if (
            not game.players.filter(id=request.user.id).exists()
            and game.players.count() < game.player_count
        ):
            game.players.add(request.user)

        if (
            game.players.count() <= game.player_count
            and game.players.filter(id=request.user.id).exists()
        ):
            return django.shortcuts.render(
                request,
                "game/lobby.html",
                {"game": game, "player_count": game.players.count()},
            )

        return django.http.HttpResponseForbidden("The lobby is full.")


@django.utils.decorators.method_decorator(
    django.views.decorators.csrf.csrf_exempt,
    name="dispatch",
)
class KickPlayerView(django.views.View):
    def post(self, request, code):
        game = django.shortcuts.get_object_or_404(game_models.Game, code=code)

        if game.host != request.user:
            return django.http.JsonResponse(
                {"error": "You are not a host!"},
                status=403,
            )

        data = json.loads(request.body)
        username = data.get("username")

        try:
            player = game.players.get(username=username)
            game.players.remove(player)
            return django.http.JsonResponse(
                {"message": f"Player {username} kicked."},
            )
        except game_models.Player.DoesNotExist:
            return django.http.JsonResponse(
                {"error": "Player not found."},
                status=404,
            )


def get_lobby_data(request, code):
    game = django.shortcuts.get_object_or_404(game_models.Game, code=code)

    players_data = list(game.players.values("username"))

    return django.http.JsonResponse(
        {
            "players": players_data,
            "status": game.status,
            "is_full": game.players.count == game.player_count,
        },
    )
