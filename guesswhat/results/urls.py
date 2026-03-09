import django.urls

import results.views

app_name = "results"

urlpatterns = [
    django.urls.path(
        "<code>/",
        results.views.ResultsView.as_view(),
        name="results",
    ),
]
