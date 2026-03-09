import http

import django.contrib.auth.models
import django.test

import users.middleware

__all__ = []


auth_user_model = django.contrib.auth.models.User


class ProxyUserMiddlewareTest(django.test.TestCase):
    def setUp(self):
        self.factory = django.test.RequestFactory()
        self.user = auth_user_model.objects.create_user(
            username="testuser",
            password="password",
        )
        self.middleware = users.middleware.ProxyUserMiddleware(
            lambda request: None,
        )

    def test_authenticated_user(self):
        self.client.login(username="testuser", password="password")
        request = self.factory.get("/")
        request.user = self.user
        self.middleware(request)
        self.assertIsNotNone(request.user)

    def test_unauthenticated_user(self):
        request = self.factory.get("/")
        request.user = django.contrib.auth.models.AnonymousUser()
        self.middleware(request)
        self.assertIsInstance(
            request.user,
            django.contrib.auth.models.AnonymousUser,
        )


class ReferrerMiddlewareTest(django.test.TestCase):
    def setUp(self):
        self.factory = django.test.RequestFactory()
        self.middleware = users.middleware.ReferrerMiddleware(
            lambda request: django.http.HttpResponse(),
        )

    def test_valid_referer_password_change(self):
        request = self.factory.get(
            "/auth/password_change/done/",
            HTTP_REFERER="/auth/password_change/",
        )
        response = self.middleware(request)
        self.assertIsInstance(response, django.http.HttpResponse)

    def test_invalid_referer_password_change(self):
        request = self.factory.get(
            "/auth/password_change/done/",
            HTTP_REFERER="/some/other/path/",
        )
        response = self.middleware(request)
        self.assertEqual(response.status_code, http.HTTPStatus.FORBIDDEN)
