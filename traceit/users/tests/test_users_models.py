import django.conf
import django.contrib.auth.models
import django.core
import django.test
import django.urls
import parameterized

import users.models

__all__ = []


class UsersTests(django.test.TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()

        cls.signup_data = {
            "email": "test@mail.ru",
            "username": "test_username_lol",
            "password1": "asdkl;u@MKF4",
            "password2": "asdkl;u@MKF4",
        }

        cls.active_user = django.contrib.auth.models.User.objects.create_user(
            username="active_user",
            email="test2@mail.com",
            password="passwoo231231",
            is_active=True,
        )

        cls.nonactive_user = (
            django.contrib.auth.models.User.objects.create_user(
                username="nonactive_user",
                email="test3@mail.com",
                password="passwoo23231231",
                is_active=False,
            )
        )

    def test_signup_successful(self):
        count = django.contrib.auth.models.User.objects.count()
        django.test.Client().post(
            django.urls.reverse("users:signup"),
            data=self.signup_data,
            follow=True,
        )
        self.assertEqual(
            count + 1,
            django.contrib.auth.models.User.objects.count(),
        )

    @parameterized.parameterized.expand(
        [
            ("active_user",),
            ("test2@mail.com",),
        ],
    )
    def test_login(self, username):
        login_data = {
            "username": username,
            "password": "passwoo231231",
        }
        self.client.post(
            django.urls.reverse("users:login"),
            data=login_data,
            follow=True,
        )

        user_context = self.client.get(
            django.urls.reverse("homepage:home"),
        ).context["user"]

        self.assertEqual(user_context.username, "active_user")

    @parameterized.parameterized.expand(
        [
            ["ex@gmail.com", "ex@gmail.com"],
            ["ars.plmr@yandex.ru", "ars-plmr@yandex.ru"],
            ["example@yandex.ru", "example@ya.ru"],
        ],
    )
    def test_normalization_email(self, email1, email2):
        old_users = users.models.Profile.objects.count()
        django.test.Client().post(
            django.urls.reverse("users:signup"),
            data={
                "username": "username7",
                "email": email1,
                "password1": "P@ssqwerty",
                "password2": "P@ssqwerty",
            },
        )
        django.test.Client().post(
            django.urls.reverse("users:signup"),
            data={
                "username": "username7",
                "email": email2,
                "password1": "P@ssqwerty",
                "password2": "P@ssqwerty",
            },
        )
        self.assertEqual(old_users + 1, users.models.Profile.objects.count())
