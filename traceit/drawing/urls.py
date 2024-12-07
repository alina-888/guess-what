import django.urls

import drawing.views

app_name = "drawing"

urlpatterns = [
    django.urls.path(
        "",
        drawing.views.DrawView.as_view(),
        name="draw",
    ),
]