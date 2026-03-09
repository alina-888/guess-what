import django.conf
import django.contrib.auth.models
import django.core
import django.test
import django.urls

import users.models

__all__ = []


class UserLockoutTests(django.test.TestCase):
    def setUp(self):
        self.user = django.contrib.auth.models.User.objects.create_user(
            username="testuser",
            email="testuser@example.com",
            password="correct_password",
        )
        self.profile = users.models.Profile.objects.create(user=self.user)
        self.profile.attempts_count = 0
        self.profile.save()

    @django.test.override_settings(DEBUG=False)
    def test_user_lockout_after_failed_attempts(self):
        self.assertTrue(self.user.is_active)

        for _ in range(django.conf.settings.MAX_AUTH_ATTEMPTS):
            self.client.post(
                django.urls.reverse("users:login"),
                {
                    "username": "testuser",
                    "password": "wrong_password",
                },
            )
            self.user.refresh_from_db()

        self.assertFalse(self.user.is_active)
        self.assertEqual(
            self.user.profile.attempts_count,
            django.conf.settings.MAX_AUTH_ATTEMPTS,
        )

    def test_reactivation_email_sent_on_lockout(self):
        for _ in range(django.conf.settings.MAX_AUTH_ATTEMPTS):
            self.client.post(
                django.urls.reverse("users:login"),
                {
                    "username": "testuser",
                    "password": "wrong_password",
                },
            )

        self.assertEqual(len(django.core.mail.outbox), 1)
        self.assertIn("Активация аккаунта", django.core.mail.outbox[0].subject)
        self.assertIn(self.user.email, django.core.mail.outbox[0].to)

    def test_successful_login_resets_attempt_count(self):
        self.client.post(
            django.urls.reverse("users:login"),
            {
                "username": "testuser",
                "password": "wrong_password",
            },
        )
        self.user.refresh_from_db()
        self.assertEqual(self.user.profile.attempts_count, 1)

        self.client.post(
            django.urls.reverse("users:login"),
            {
                "username": "testuser",
                "password": "correct_password",
            },
        )

        self.user.refresh_from_db()
        self.assertEqual(self.user.profile.attempts_count, 0)
