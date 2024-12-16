import http

import django.contrib.auth.models
import django.test
import django.urls

import game.models as game_models


class GameSettingsViewTestCase(django.test.TestCase):
    def setUp(self):
        self.user = django.contrib.auth.models.User.objects.create_user(
            username="testuser",
            password="password",
        )
        self.client.login(username="testuser", password="password")

    def test_get_create_lobby(self):
        response = self.client.get(django.urls.reverse("game:create-lobby"))
        self.assertEqual(response.status_code, http.HTTPStatus.OK)
        self.assertTemplateUsed(response, "game/create_lobby.html")

    def test_post_create_lobby(self):
        response = self.client.post(
            django.urls.reverse("game:create-lobby"),
            data={"player_count": 4, "round_time": 120},
        )
        self.assertEqual(response.status_code, http.HTTPStatus.FOUND)
        game = game_models.Game.objects.get(host=self.user)
        self.assertEqual(game.player_count, 4)
        self.assertEqual(game.round_time, 120)


class LobbyViewTestCase(django.test.TestCase):
    def setUp(self):
        self.host = django.contrib.auth.models.User.objects.create_user(
            username="host",
            password="password",
        )
        self.player = django.contrib.auth.models.User.objects.create_user(
            username="player",
            password="password",
        )
        self.game = game_models.Game.objects.create(
            host=self.host,
            player_count=1,
        )

    def test_join_lobby(self):
        self.client.login(username="player", password="password")
        response = self.client.get(
            django.urls.reverse("game:game-lobby", args=[self.game.code]),
        )
        self.assertEqual(response.status_code, http.HTTPStatus.OK)
        self.assertIn(self.player, self.game.players.all())

    def test_lobby_full(self):
        self.client.login(username="player", password="password")
        self.game.players.add(self.host)
        response = self.client.get(
            django.urls.reverse("game:game-lobby", args=[self.game.code]),
        )
        self.assertEqual(response.status_code, http.HTTPStatus.FORBIDDEN)


class KickPlayerViewTestCase(django.test.TestCase):
    def setUp(self):
        self.host = django.contrib.auth.models.User.objects.create_user(
            username="host",
            password="password",
        )
        self.player = django.contrib.auth.models.User.objects.create_user(
            username="player",
            password="password",
        )
        self.game = game_models.Game.objects.create(
            host=self.host,
            player_count=2,
        )
        self.game.players.add(self.player)
        self.client.login(username="host", password="password")

    def test_kick_player(self):
        response = self.client.post(
            django.urls.reverse("game:kick-player", args=[self.game.code]),
            data={"username": "player"},
            content_type="application/json",
        )
        self.assertEqual(response.status_code, http.HTTPStatus.OK)
        self.assertNotIn(self.player, self.game.players.all())
