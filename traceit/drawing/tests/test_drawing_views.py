import http

import django.contrib.auth
import django.test
import django.urls

import game.models

User = django.contrib.auth.get_user_model()


class DrawViewTests(django.test.TestCase):
    def setUp(self):
        self.client = django.test.Client()
        self.user = User.objects.create_user(
            username="testuser",
            password="12345",
        )
        self.game = game.models.Game.objects.create(
            code="test-code",
            status=game.models.Game.GameStatus.DRAWING1,
        )
        self.task1 = game.models.Task.objects.create(
            game=self.game,
            artist1=self.user,
        )

    def test_get_drawing_page_with_drawing1_status(self):
        self.client.login(username="testuser", password="12345")
        response = self.client.get(
            django.urls.reverse("draw", args=[self.game.code]),
        )
        self.assertEqual(response.status_code, http.HTTPStatus.OK)
        self.assertTemplateUsed(response, "drawing/drawing.html")
        self.assertContains(response, "game")
        self.assertContains(response, "task")

    def test_get_drawing_page_redirects_if_not_artist1(self):
        self.client.login(username="testuser", password="12345")
        self.game.status = game.models.Game.GameStatus.DRAWING1
        self.game.save()
        User.objects.create_user(username="otheruser", password="12345")
        self.client.login(username="otheruser", password="12345")
        response = self.client.get(
            django.urls.reverse("draw", args=[self.game.code]),
        )
        self.assertEqual(response.status_code, http.HTTPStatus.FOUND)

    def test_post_drawing_updates_task(self):
        self.client.login(username="testuser", password="12345")
        with open("path/to/test_image.png", "rb") as drawing:
            response = self.client.post(
                django.urls.reverse("draw", args=[self.game.code]),
                {"drawing": drawing},
            )

        self.assertEqual(response.status_code, http.HTTPStatus.OK)
        self.task1.refresh_from_db()
        self.assertTrue(self.task1.artist1_finished)
        self.assertIsNotNone(self.task1.drawing1)


class GetTaskDataViewTests(django.test.TestCase):
    def setUp(self):
        self.client = django.test.Client()
        self.user = User.objects.create_user(
            username="testuser",
            password="12345",
        )
        self.game = game.models.Game.objects.create(
            code="test-code",
            status=game.models.Game.GameStatus.DRAWING1,
        )
        self.task1 = game.models.Task.objects.create(
            game=self.game,
            artist1=self.user,
        )

    def test_get_task_data_updates_status(self):
        self.client.login(username="testuser", password="12345")
        response = self.client.get(
            django.urls.reverse("get_task_data", args=[self.game.code]),
        )
        self.assertEqual(response.status_code, http.HTTPStatus.OK)
        self.assertJSONEqual(
            response.content,
            {"game_status": game.models.Game.GameStatus.DRAWING1},
        )

        self.task1.artist1_finished = True
        self.task1.save()
        response = self.client.get(
            django.urls.reverse("get_task_data", args=[self.game.code]),
        )
        self.assertEqual(response.status_code, http.HTTPStatus.OK)
        self.assertJSONEqual(
            response.content,
            {"game_status": game.models.Game.GameStatus.DRAWING2},
        )

    def test_get_task_data_updates_status_to_guess(self):
        self.client.login(username="testuser", password="12345")
        self.task1.artist1_finished = True
        self.task1.save()

        self.task2 = game.models.Task.objects.create(
            game=self.game,
            artist2=self.user,
        )

        response = self.client.get(
            django.urls.reverse("get_task_data", args=[self.game.code]),
        )
        self.assertEqual(response.status_code, http.HTTPStatus.OK)
        self.assertJSONEqual(
            response.content,
            {"game_status": game.models.Game.GameStatus.GUESS},
        )
