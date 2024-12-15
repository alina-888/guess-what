from django.urls import path

from guess import views

app_name = "guess"

urlpatterns = [
    path("<uuid:code>/", views.GuessView.as_view(), name="guess"),
]