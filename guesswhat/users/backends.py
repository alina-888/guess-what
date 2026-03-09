import django.conf
import django.contrib.auth.backends
import django.core.exceptions
import django.core.validators
import django.utils.timezone

import users.models

__all__ = []


class LoginBackend(django.contrib.auth.backends.ModelBackend):
    def authenticate(self, request, username, password):
        try:
            django.core.validators.validate_email(username)
            is_email = True
        except django.core.exceptions.ValidationError:
            is_email = False

        user = None
        if is_email:
            try:
                user = users.models.ProxyUser.objects.by_mail(username)
            except users.models.ProxyUser.DoesNotExist:
                return None
        else:
            try:
                user = users.models.ProxyUser.objects.get(username=username)
            except users.models.ProxyUser.DoesNotExist:
                return None

        if not hasattr(user, "profile"):
            user.profile = users.models.Profile.objects.create(user=user)

        if user.check_password(password):
            user.profile.attempts_count = 0
            user.profile.activation_sent_at = None
            user.profile.save()
            return user if self.user_can_authenticate(user) else None

        user.profile.attempts_count += 1
        user.profile.save()
        if (
            user.profile.attempts_count
            >= django.conf.settings.MAX_AUTH_ATTEMPTS
        ):
            user.is_active = False
            user.profile.activation_sent_at = django.utils.timezone.now()
            user.save()
            user.profile.save()
            user.profile.send_reactivation_email(request)

        return None
