import http

import django.test
import django.urls

__all__ = []


class StaticUrlTests(django.test.TestCase):
    def test_about_endpoint(self):
        response = self.client.get(django.urls.reverse("about:description"))
        self.assertEqual(
            response.status_code,
            http.HTTPStatus.OK,
            "Ошибка: URL '/about/' не возвращает статус 200 OK.",
        )
