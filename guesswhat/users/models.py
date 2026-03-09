import pathlib

import django.conf
import django.contrib.auth.models
import django.core.mail
import django.core.management
import django.db
import django.urls
import sorl.thumbnail

__all__ = []


class UserManager(django.contrib.auth.models.UserManager):
    def active(self):
        return (
            self.get_queryset().filter(is_active=True).only("id", "username")
        )

    def get_user_detail(self, pk):
        return (
            self.get_queryset()
            .filter(pk=pk)
            .select_related("profile")
            .only(
                "first_name",
                "last_name",
                "profile__image",
            )
        )

    def normalize_email(self, email):
        email = super().normalize_email(email)
        if not email or "@" not in email:
            return None

        email = email.lower().strip()
        left_part, domain_part = email.split("@", 1)

        left_part = left_part.split("+", 1)[0]
        domain_part = domain_part.replace("ya.ru", "yandex.ru")

        if domain_part == "gmail.com":
            left_part = left_part.replace(".", "")
        elif domain_part == "yandex.ru":
            left_part = left_part.replace(".", "-")

        return f"{left_part}@{domain_part}"

    def by_mail(self, email):
        normalized_email = self.normalize_email(email)
        return self.get_queryset().get(email=normalized_email)


class Profile(django.db.models.Model):
    def get_avatar_path(self, filename):
        print(pathlib.Path("uploads"))
        with open("./a.log", "w") as f:
            f.write(pathlib.Path("uploads"))

        return (
            pathlib.Path("uploads")
            / f"avatar_user_{str(self.user.id)}.{filename.split('.')[-1]}"
        )

    user = django.db.models.OneToOneField(
        django.contrib.auth.models.User,
        on_delete=django.db.models.deletion.CASCADE,
    )

    image = django.db.models.ImageField(
        "profile image",
        blank=True,
        null=True,
        upload_to=get_avatar_path,
    )

    attempts_count = django.db.models.PositiveIntegerField(default=0)
    activation_sent_at = django.db.models.DateTimeField(null=True, blank=True)

    def send_reactivation_email(self, request):
        activation_link = request.build_absolute_uri(
            django.urls.reverse(
                "users:reactivate",
                kwargs={"username": self.user.username},
            ),
        )

        msg_text = (
            "Ваш аккаунт был заблокирован из-за слишком большого количества "
            "неудачных попыток входа. Для активации перейдите по ссылке, "
            "указанной в данном письме.\n"
            f"Ссылка для активации (действительна неделю): {activation_link}"
        )

        django.core.mail.send_mail(
            "Активация аккаунта",
            msg_text,
            django.conf.settings.DEFAULT_FROM_EMAIL,
            [self.user.email],
            fail_silently=False,
        )

    def get_image_300x300(self):
        return sorl.thumbnail.get_thumbnail(
            self.image,
            "300x300",
            crop="center",
            quality=51,
        )

    def image_tmb(self):
        if self.image:
            return django.utils.safestring.mark_safe(
                f'<img src="{self.get_image_300x300().url}">',
            )

        return "изображения нет"

    image_tmb.short_description = "превью (300x300)"
    image_tmb.allow_tags = True

    class Meta:
        verbose_name = "дополнительное поле"
        verbose_name_plural = "дополнительные поля"


class ProxyUser(django.contrib.auth.models.User):
    objects = UserManager()

    class Meta(django.contrib.auth.models.User.Meta):
        proxy = True
