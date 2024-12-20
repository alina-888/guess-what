import django.urls

import game.views

app_name = "game"

urlpatterns = [
    django.urls.path(
        "create/",
        game.views.GameSettingsView.as_view(),
        name="create-lobby",
    ),
    django.urls.path(
        "error/",
        game.views.ErrorPageView.as_view(),
        name="error-page",
    ),
    django.urls.path(
        "lobby/<uuid:code>/",
        game.views.JoinGameView.as_view(),
        name="game-lobby",
    ),
    django.urls.path(
        "<uuid:code>/",
        game.views.GameLobbyView.as_view(),
        name="game-play",
    ),
    django.urls.path(
        "get_lobby_data/<uuid:code>/",
        game.views.get_lobby_data,
        name="get-lobby-data",
    ),
    django.urls.path(
        "kick/<uuid:code>/",
        game.views.KickPlayerView.as_view(),
        name="kick-player",
    ),
    django.urls.path(
        "open_lobbies/",
        game.views.OpenLobbiesView.as_view(),
        name="open-lobbies",
    ),
]
