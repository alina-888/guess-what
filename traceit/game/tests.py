import http

import django.test

__all__ = []


class StaticUrlTests(django.test.TestCase):
    def test_create_lobby_endpoint(self):
        response = self.client.get(
            django.urls.reverse("game:create-lobby"),
        )
        self.assertEqual(
            response.status_code,
            http.HTTPStatus.OK,
            "URL '/game/create_lobby/' не возвращает статус 200 OK.",
        )
