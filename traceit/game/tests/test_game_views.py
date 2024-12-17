import http
import json

import django.contrib.auth.models
import django.test
import django.urls

import game.models as game_models
import game.views as game_views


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


User = django.contrib.auth.models.User


class GetLobbyDataTests(django.test.TestCase):
    def setUp(self):
        self.factory = django.test.RequestFactory()
        self.host_user = User.objects.create_user(
            username="host",
            password="password",
        )
        self.player_user1 = User.objects.create_user(
            username="player1",
            password="password",
        )
        self.player_user2 = User.objects.create_user(
            username="player2",
            password="password",
        )
        self.game = game_models.Game.objects.create(host=self.host_user)

    def test_no_players_joined_for_10_minutes(self):
        self.game.created_on = (
            django.utils.timezone.now()
            - django.utils.timezone.timedelta(minutes=15)
        )
        self.game.players.add(self.player_user1)
        self.game.save()

        request = self.factory.get("/lobby/" + str(self.game.code))
        request.user = self.host_user

        response = game_views.get_lobby_data(request, self.game.code)

        self.assertEqual(response.status_code, http.HTTPStatus.BAD_REQUEST)
        self.assertEqual(
            json.loads(response.content),
            {"error": "No one joined the lobby for 10 minutes."},
        )

    def test_host_did_not_start_game_for_20_minutes(self):
        self.game.created_on = (
            django.utils.timezone.now()
            - django.utils.timezone.timedelta(minutes=21)
        )
        self.game.players.add(self.player_user1)
        self.game.players.add(self.player_user2)
        self.game.save()

        request = self.factory.get("/lobby/" + str(self.game.code))
        request.user = self.host_user

        response = game_views.get_lobby_data(request, self.game.code)

        self.assertEqual(response.status_code, http.HTTPStatus.BAD_REQUEST)
        self.assertEqual(
            json.loads(response.content),
            {"error": "The host did not start the game for 20 minutes."},
        )

    def test_valid_lobby_data(self):
        self.game.players.add(self.player_user1)
        self.game.players.add(self.player_user2)
        self.game.save()

        request = self.factory.get("/lobby/" + str(self.game.code))
        request.user = self.host_user

        response = game_views.get_lobby_data(request, self.game.code)

        self.assertEqual(response.status_code, http.HTTPStatus.OK)
        players = [
            {"username": self.player_user1.username},
            {"username": self.player_user2.username},
        ]

        self.assertEqual(json.loads(response.content)["players"], players)
        self.assertEqual(
            json.loads(response.content)["status"],
            self.game.status,
        )
        self.assertEqual(
            json.loads(response.content)["is_full"],
            self.game.is_lobby_full(),
        )
