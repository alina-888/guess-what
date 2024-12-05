import re

import django.utils.deprecation

import users.models

__all__ = []


class ProxyUserMiddleware(django.utils.deprecation.MiddlewareMixin):
    def __init__(self, get_response):
        self.get_response = get_response
        self.model = users.models.ProxyUser

    def __call__(self, request):
        if request.user.is_authenticated:
            proxy_user = users.models.ProxyUser.objects.filter(
                pk=request.user.pk,
            ).first()
            if proxy_user:
                request.user = proxy_user

        return self.get_response(request)


class ReferrerMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.path == "/auth/password_change/done/":
            referer = request.META.get("HTTP_REFERER")
            if not referer or "/auth/password_change/" not in referer:
                return django.http.HttpResponseForbidden(
                    "Access is prohibited",
                )

        if request.path == "/auth/reset/done/":
            referer = request.META.get("HTTP_REFERER")
            if not referer or not re.search(
                r"/auth/reset/[A-Za-z0-9_\-]+/[A-Za-z0-9_\-]+/$",
                referer,
            ):
                return django.http.HttpResponseForbidden(
                    "Access is prohibited",
                )

        if request.path == "/auth/password_reset/done/":
            referer = request.META.get("HTTP_REFERER")
            if not referer or "/auth/password_reset/" not in referer:
                return django.http.HttpResponseForbidden(
                    "Access is prohibited",
                )

        return self.get_response(request)
