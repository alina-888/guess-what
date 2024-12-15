from django.urls import path

from game import views

app_name = "game"

urlpatterns = [
    path("create/", views.GameSettingsView.as_view(), name="create-lobby"),
    path(
        "lobby/<uuid:code>/",
        views.JoinGameView.as_view(),
        name="game-lobby",
    ),
    path("<uuid:code>/", views.GameLobbyView.as_view(), name="game-play"),
    path(
        "get_lobby_data/<uuid:code>/",
        views.get_lobby_data,
        name="get-lobby-data",
    ),
    path(
        "kick/<uuid:code>/",
        views.KickPlayerView.as_view(),
        name="kick-player",
    ),
]
