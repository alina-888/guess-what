import json
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse, HttpResponseForbidden, HttpResponseRedirect
from django.shortcuts import render, get_object_or_404
from django.utils.decorators import method_decorator
from django.views import View
from django.views.decorators.csrf import csrf_exempt
from game.forms import CreateLobbyForm
from game.models import Game
import django


class GameSettingsView(View):
    def get(self, request):
        form = CreateLobbyForm()
        return render(request, "game/create_lobby.html", {"form": form})

    def post(self, request):
        form = CreateLobbyForm(request.POST)
        if form.is_valid():
            game = Game.objects.create(
                host=request.user,
                round_time=form.cleaned_data["round_time"],
                player_count=form.cleaned_data["player_count"],
            )
            return HttpResponseRedirect(f"/game/lobby/{game.code}/")
        return render(request, "game/create_lobby.html", {"form": form})


class GameLobbyView(View):
    def get(self, request, code):
        game = get_object_or_404(Game, code=code)

        if game.status == Game.GameStatus.DRAWING1:
            return render(request, "game/play.html", {"game": game})

        return HttpResponseRedirect(f"/game/lobby/{code}/")

    def post(self, request, code):
        game = get_object_or_404(Game, code=code)

        if request.user != game.host:
            return HttpResponseForbidden("Only the host can start the game.")

        game.status = Game.GameStatus.DRAWING1
        game.save()

        return HttpResponseRedirect(f"/drawing/{code}/")


class LobbyView(django.views.View):
    def get(self, request, code):
        game = django.shortcuts.get_object_or_404(Game, code=code)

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



@method_decorator(csrf_exempt, name="dispatch")
class KickPlayerView(View):
    def post(self, request, code):
        game = get_object_or_404(Game, code=code)

        if game.host != request.user:
            return JsonResponse({"error": "You are not a host!"}, status=403)

        data = json.loads(request.body)
        username = data.get("username")

        try:
            player = game.players.get(username=username)
            game.players.remove(player)
            return JsonResponse({"message": f"Player {username} kicked."})
        except Game.players.model.DoesNotExist:
            return JsonResponse({"error": "Player not found."}, status=404)


def get_lobby_data(request, code):
    game = get_object_or_404(Game, code=code)

    players_data = list(game.players.values("username"))

    return JsonResponse(
        {
            "players": players_data,
            "status": game.status,
            "is_full": game.is_lobby_full(),
        }
    )
