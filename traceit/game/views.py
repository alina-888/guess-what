import datetime
import http
import json
import random

import django
import django.contrib.auth.mixins
import django.http
import django.shortcuts
import django.utils
import django.utils.decorators
import django.views
import django.views.decorators.csrf

import game.forms as game_forms
import game.models as game_models
import game.words as game_words

__all__ = []


class ErrorPageView(django.views.generic.TemplateView):
    template_name = "game/error_page.html"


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
        is_public = request.POST.get("is_public") == "on"
        if form.is_valid():
            game = game_models.Game.objects.create(
                host=request.user,
                round_time=form.cleaned_data["round_time"],
                player_count=form.cleaned_data["player_count"],
                is_public=is_public,
            )
            return django.http.HttpResponseRedirect(
                f"/game/lobby/{game.code}/",
            )

        return django.shortcuts.render(
            request,
            "game/create_lobby.html",
            {"form": form},
        )


def is_duplicate_phrase(phrase, phrases):
    for p in phrases:
        if (
            p["adjective"] == phrase["adjective"]
            or p["noun"] == phrase["noun"]
        ):
            return False

    return True


class GameLobbyView(django.views.View):
    def get(self, request, code):
        game = django.shortcuts.get_object_or_404(game_models.Game, code=code)

        user = request.user

        if game.status == game_models.Game.GameStatus.DRAWING1:
            task = game_models.Task.objects.filter(
                game=game,
                artist1=user,
            ).first()

            if not task.artist1_finished:
                return django.http.HttpResponseRedirect(f"/drawing/{code}/")

        if game.status == game_models.Game.GameStatus.DRAWING2:
            task = game_models.Task.objects.filter(
                game=game,
                artist2=user,
            ).first()

            if not task.artist2_finished:
                return django.http.HttpResponseRedirect(f"/drawing/{code}/")

        if game.status == game_models.Game.GameStatus.GUESS:
            return django.http.HttpResponseRedirect(f"/guess/{code}/")

        if game.status == game_models.Game.GameStatus.VOTE:
            return django.http.HttpResponseRedirect(f"/vote/{code}/")

        return django.shortcuts.render(
            request,
            "game/await.html",
            {"game": game},
        )

    def post(self, request, code):
        game = django.shortcuts.get_object_or_404(game_models.Game, code=code)

        if request.user != game.host:
            return django.http.HttpResponseForbidden(
                "Only the host can start the game.",
            )

        self.assign_tasks(game)
        game.status = game_models.Game.GameStatus.DRAWING1
        game.save()

        return django.http.HttpResponseRedirect(f"/drawing/{code}/")

    def assign_tasks(self, game):
        if not game.tasks.exists():
            players = list(game.players.all())
            if len(players) < 2:
                raise ValueError("Too few players")

            tasks = []
            phrases = []
            random.shuffle(players)
            for i in range(len(players)):
                artist1 = players[i]
                artist2 = players[(i + 1) % len(players)]
                phrase = game_words.generate_phrase()
                while not is_duplicate_phrase(phrase, phrases):
                    phrase = game_words.generate_phrase()

                phrases.append(phrase)
                task = game_models.Task(
                    game=game,
                    adjective=phrase["adjective"],
                    noun=phrase["noun"],
                    artist1=artist1,
                    artist2=artist2,
                )
                tasks.append(task)

            game_models.Task.objects.bulk_create(tasks)


class JoinGameView(
    django.contrib.auth.mixins.LoginRequiredMixin,
    django.views.View,
):
    def get(self, request, code):
        game = django.shortcuts.get_object_or_404(game_models.Game, code=code)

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
                status=http.HTTPStatus.FORBIDDEN,
            )

        data = json.loads(request.body)
        username = data.get("username")

        try:
            player = game.players.get(username=username)
            game.players.remove(player)
            return django.http.JsonResponse(
                {"message": f"Player {username} kicked."},
            )
        except game_models.Game.players.model.DoesNotExist:
            return django.http.JsonResponse(
                {"error": "Player not found."},
                status=http.HTTPStatus.NOT_FOUND,
            )


class OpenLobbiesView(django.views.View):
    def get(self, request):
        games = game_models.Game.objects.filter(
            is_public=True,
            status="NS",
            created_on__gte=django.utils.timezone.now()
            - datetime.timedelta(minutes=5),
        )
        return django.shortcuts.render(
            request,
            "game/open_lobbies.html",
            {"games": games},
        )


def get_lobby_data(request, code):
    game = django.shortcuts.get_object_or_404(game_models.Game, code=code)

    if (
        game.players.count() == 1
        and django.utils.timezone.now() - game.created_on
        > django.utils.timezone.timedelta(minutes=10)
    ):
        return django.http.JsonResponse(
            {
                "error": "No one joined the lobby for 10 minutes.",
            },
            status=http.HTTPStatus.BAD_REQUEST,
        )

    if (
        django.utils.timezone.now() - game.created_on
        > django.utils.timezone.timedelta(minutes=20)
    ):
        return django.http.JsonResponse(
            {
                "error": "The host did not start the game for 20 minutes.",
            },
            status=http.HTTPStatus.BAD_REQUEST,
        )

    players_data = list(game.players.values("username"))

    return django.http.JsonResponse(
        {
            "players": players_data,
            "status": game.status,
            "is_full": game.is_lobby_full(),
        },
    )
