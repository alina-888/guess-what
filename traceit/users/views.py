import datetime

import django.conf
import django.contrib.auth
import django.contrib.auth.decorators
import django.contrib.auth.mixins
import django.contrib.auth.models
import django.contrib.messages
import django.core.mail
import django.http
import django.shortcuts
import django.urls
import django.utils.timezone
import django.views.generic

import users.forms
import users.models


__all__ = []


class SignUpView(django.views.generic.FormView):
    template_name = "users/signup.html"
    form_class = users.forms.SignUpForm

    def form_valid(self, form):
        user = form.save()

        users.models.Profile.objects.create(user=user)

        if django.conf.settings.DEFAULT_USER_IS_ACTIVE:
            user.is_active = True
            user.save()

        activation_link = self.request.build_absolute_uri(
            django.urls.reverse(
                "users:activate",
                kwargs={"username": user.username},
            ),
        )

        msg_text = (
            f"Вам необходимо активировать аккаунт в течение 12 часов после "
            "регистрации. "
            f"Для активации перейдите по ссылке, указанной в данном письме.\n"
            f"Ссылка для активации: {activation_link}"
        )

        django.core.mail.send_mail(
            "Активация аккаунта",
            msg_text,
            django.conf.settings.DJANGO_MAIL,
            [user.email],
        )

        django.contrib.auth.login(
            self.request,
            user,
            backend="users.backends.LoginBackend",
        )

        return django.shortcuts.redirect(django.urls.reverse("homepage:home"))

    def form_invalid(self, form):
        return super().form_invalid(form)


class ActivateUserView(django.views.generic.View):
    def get(self, request, username, *args, **kwargs):
        try:
            user = django.contrib.auth.models.User.objects.get(
                username=username,
            )
        except django.contrib.auth.models.User.DoesNotExist:
            return django.http.HttpResponseNotFound(
                "Пользователь не найден или время активации истекло",
            )

        if (
            django.utils.timezone.now() - datetime.timedelta(hours=12)
            <= user.date_joined
        ):
            user.is_active = True
            user.save()
            return django.shortcuts.redirect("users:login")

        return django.http.HttpResponseNotFound(
            "Пользователь не найден или время активации истекло",
        )


class ReactivateUserView(django.views.generic.View):
    def get(self, request, username, *args, **kwargs):
        profile = django.shortcuts.get_object_or_404(
            users.models.Profile,
            user__username=username,
        )

        if (
            profile.activation_sent_at
            and django.utils.timezone.now() - profile.activation_sent_at
            > datetime.timedelta.timedelta(days=7)
        ):
            django.contrib.messages.error(
                request,
                "Ссылка для активации больше не действительна. Обратитесь в "
                "поддержку.",
            )
            return django.shortcuts.redirect("users:login")

        profile.user.is_active = True
        profile.user.save()
        django.contrib.messages.success(
            request,
            "Ваш аккаунт успешно активирован.",
        )
        return django.shortcuts.redirect("users:login")


class UserList(django.views.generic.ListView):
    queryset = users.models.ProxyUser.objects.active().all()
    template_name = "users/user_list.html"
    context_object_name = "users"


class UserDetail(django.views.generic.DetailView):
    template_name = "users/user_detail.html"
    context_object_name = "user"

    def get_queryset(self):
        pk = self.kwargs.get("pk")
        return users.models.ProxyUser.objects.get_user_detail(pk)


class Profile(
    django.contrib.auth.mixins.LoginRequiredMixin,
    django.views.generic.View,
):
    template_name = "users/profile.html"

    def get_context_data(self, **kwargs):
        context = kwargs
        return context

    def get(self, request, *args, **kwargs):
        user = request.user
        user_form = users.forms.UserEditForm(
            initial={
                "first_name": user.first_name or "",
                "last_name": user.last_name or "",
                "username": user.username,
                "email": user.email,
            },
            instance=user,
        )

        profile_form = users.forms.ProfileEditForm(
            initial={
                "image": user.profile.image,
            },
            instance=user.profile,
        )

        context = self.get_context_data(
            user_form=user_form,
            profile_form=profile_form,
        )
        return django.shortcuts.render(request, self.template_name, context)

    def post(self, request, *args, **kwargs):
        user = request.user

        user_form = users.forms.UserEditForm(
            request.POST,
            instance=user,
        )
        profile_form = users.forms.ProfileEditForm(
            request.POST,
            request.FILES,
            instance=user.profile,
        )

        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_instance = profile_form.save(commit=False)
            profile_instance.user = user
            profile_instance.save()

            return django.shortcuts.redirect(
                django.urls.reverse("users:profile"),
            )

        context = self.get_context_data(
            user_form=user_form,
            profile_form=profile_form,
        )
        return self.re(context)
