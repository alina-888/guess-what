import django.conf
import django.conf.urls.static
import django.contrib.admin
import django.contrib.auth.urls
import django.urls


import users.urls

urlpatterns = [
    django.urls.path("", django.urls.include("homepage.urls")),
    django.urls.path("about/", django.urls.include("about.urls")),
    django.urls.path("admin/", django.contrib.admin.site.urls),
    django.urls.path("auth/", django.urls.include(users.urls)),
    django.urls.path("auth/", django.urls.include(django.contrib.auth.urls)),
    django.urls.path("drawing/", django.urls.include("drawing.urls")),
    django.urls.path("game/", django.urls.include("game.urls")),
    django.urls.path("guess/", django.urls.include("guess.urls")),
    django.urls.path("results/", django.urls.include("results.urls")),
]

if django.conf.settings.DEBUG:
    import debug_toolbar

    urlpatterns += [
        django.urls.path(
            "__debug__/",
            django.urls.include(debug_toolbar.urls),
        ),
    ] + django.conf.urls.static.static(
        django.conf.settings.MEDIA_URL,
        document_root=django.conf.settings.MEDIA_ROOT,
    )
