import http

import django.contrib.auth.models
import django.core.files.uploadedfile
import django.test
import django.urls

import game.models

__all__ = []


class DrawingTemplateTests(django.test.TestCase):
    def setUp(self):
        self.host_user = django.contrib.auth.models.User.objects.create_user(
            username="host",
            password="password",
        )
        self.artist1 = django.contrib.auth.models.User.objects.create_user(
            username="artist1",
            password="password",
        )
        self.artist2 = django.contrib.auth.models.User.objects.create_user(
            username="artist2",
            password="password",
        )

        self.game = game.models.Game.objects.create(
            host=self.host_user,
            player_count=2,
        )
        self.game.players.add(self.artist1, self.artist2)

        self.image = django.core.files.uploadedfile.SimpleUploadedFile(
            "test_image.png",
            b"test_image_content",
            content_type="image/png",
        )

        self.task = game.models.Task.objects.create(
            game=self.game,
            noun="cat",
            adjective="happy",
            artist1=self.artist1,
            artist2=self.artist2,
            drawing1=self.image,
        )

    def test_drawing_template_rendering_for_artist1(self):
        self.game.status = game.models.Game.GameStatus.DRAWING1
        self.game.save()

        self.client.login(username="artist1", password="password")
        response = self.client.get(
            django.urls.reverse(
                "drawing:draw",
                kwargs={"code": self.game.code},
            ),
        )

        self.assertEqual(response.status_code, http.HTTPStatus.OK)
        self.assertTemplateUsed(response, "drawing/drawing.html")
        self.assertContains(response, "artist1: artist1")
        self.assertContains(response, "artist2: artist2")
        self.assertContains(response, "noun: cat")
        self.assertContains(response, "adjective: happy")
        self.assertContains(response, "STATUS D1")

    def test_drawing_template_rendering_for_artist2(self):
        self.game.status = game.models.Game.GameStatus.DRAWING2
        self.game.save()

        self.client.login(username="artist2", password="password")
        response = self.client.get(
            django.urls.reverse(
                "drawing:draw",
                kwargs={"code": self.game.code},
            ),
        )

        self.assertEqual(response.status_code, http.HTTPStatus.OK)
        self.assertTemplateUsed(response, "drawing/drawing.html")
        self.assertContains(response, "artist1: artist1")
        self.assertContains(response, "artist2: artist2")
        self.assertContains(response, "noun: cat")
        self.assertContains(response, "adjective: happy")
        self.assertContains(response, "STATUS D2")
