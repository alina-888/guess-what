from django.urls import path

from guess import views

app_name = "guess"

urlpatterns = [
    path("<uuid:code>/", views.GuessView.as_view(), name="guess"),
    path("get_guesses/<uuid:code>/", views.get_guesses, name="get_guesses"),
    path(
        "submit_guess/<uuid:code>/",
        views.submit_new_guess,
        name="submit_new_guess",
    ),
    path("vote/<uuid:code>/", views.vote, name="vote"),
    path("finish/<uuid:code>/", views.finish, name="finish"),
]
