import uuid

import django.contrib.auth.models
import django.test

import game.models


class GameModelTestCase(django.test.TestCase):
    def setUp(self):
        self.user = django.contrib.auth.models.User.objects.create_user(
            username="test_user",
            password="password",
        )
        self.game = game.models.Game.objects.create(
            host=self.user,
            player_count=4,
            round_time=120,
        )

    def test_game_creation(self):
        self.assertEqual(self.game.host, self.user)
        self.assertEqual(self.game.player_count, 4)
        self.assertEqual(self.game.round_time, 120)
        self.assertEqual(
            self.game.status,
            game.models.Game.GameStatus.NOT_STARTED,
        )
        self.assertIsInstance(self.game.code, uuid.UUID)

    def test_is_lobby_full(self):
        self.assertFalse(self.game.is_lobby_full())
        for i in range(4):
            player = django.contrib.auth.models.User.objects.create_user(
                username=f"player_{i}",
                password="password",
            )
            self.game.players.add(player)

        self.assertTrue(self.game.is_lobby_full())


class TaskModelTestCase(django.test.TestCase):
    def setUp(self):
        self.user1 = django.contrib.auth.models.User.objects.create_user(
            username="artist1",
            password="password",
        )
        self.user2 = django.contrib.auth.models.User.objects.create_user(
            username="artist2",
            password="password",
        )
        self.game = game.models.Game.objects.create(
            host=self.user1,
            player_count=2,
            round_time=120,
        )
        self.task = game.models.Task.objects.create(
            game=self.game,
            noun="Tree",
            adjective="Beautiful",
            artist1=self.user1,
            artist2=self.user2,
        )

    def test_task_creation(self):
        self.assertEqual(self.task.noun, "Tree")
        self.assertEqual(self.task.adjective, "Beautiful")
        self.assertEqual(self.task.artist1, self.user1)
        self.assertEqual(self.task.artist2, self.user2)
        self.assertIsNone(self.task.drawing1.name)
        self.assertIsNone(self.task.drawing2.name)
        self.assertFalse(self.task.artist1_finished)
        self.assertFalse(self.task.artist2_finished)
