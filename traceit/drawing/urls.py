import django.urls

import drawing.views

app_name = "drawing"

urlpatterns = [
    django.urls.path(
        "<code>/",
        drawing.views.DrawView.as_view(),
        name="draw",
    ),
    django.urls.path(
        "get_task_data/<uuid:code>/",
        drawing.views.GetTaskDataView.as_view(),
        name="get-task-data",
    ),
]
