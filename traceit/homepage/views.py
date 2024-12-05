import django.http
import django.shortcuts
import django.views
import django.views.decorators.http

__all__ = []


class HomeView(django.views.View):
    def get(self, request):
        return django.shortcuts.render(request, "homepage/main.html")


class CreateLobbyView(django.views.View):
    def get(self, request):
        return django.shortcuts.render(request, "homepage/create_lobby.html")
