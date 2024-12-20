import django.urls

import homepage.views


app_name = "homepage"

urlpatterns = [
    django.urls.path("", homepage.views.HomeView.as_view(), name="home"),
    django.urls.path(
        "past_games/",
        homepage.views.GalleryView.as_view(),
        name="past-games",
    ),
    django.urls.path(
        "game_detail/<code>",
        homepage.views.GalleryDetailView.as_view(),
        name="game-detail",
    ),
]
