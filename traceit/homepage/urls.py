import django.urls

import homepage.views

app_name = "homepage"

urlpatterns = [
    django.urls.path("", homepage.views.HomeView.as_view(), name="home"),
    django.urls.path(
        "create_lobby/",
        homepage.views.CreateLobbyView.as_view(),
        name="create-lobby",
    ),
]
