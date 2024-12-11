import django.urls

import drawing.views

app_name = "drawing"

urlpatterns = [
    django.urls.path(
        "<code>/",
        drawing.views.DrawView.as_view(),
        name="draw",
    ),
]
