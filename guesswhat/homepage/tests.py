import http

import django.test

__all__ = []


class StaticUrlTests(django.test.TestCase):
    def test_homepage_endpoint(self):
        response = self.client.get(django.urls.reverse("homepage:home"))
        self.assertEqual(
            response.status_code,
            http.HTTPStatus.OK,
            "URL '/' не возвращает статус 200 OK.",
        )
