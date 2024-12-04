import django.contrib.auth.forms
import django.contrib.auth.models
import django.forms
import django.forms.fields

import users.models


__all__ = []


class SignUpForm(django.contrib.auth.forms.UserCreationForm):
    email = django.forms.EmailField(
        required=True,
    )

    class Meta(django.contrib.auth.forms.UserCreationForm.Meta):
        model = django.contrib.auth.models.User

        fields = [
            django.contrib.auth.models.User.username.field.name,
            django.contrib.auth.models.User.email.field.name,
        ]


class ProfileEditForm(django.forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    class Meta:
        model = users.models.Profile

        fields = [
            users.models.Profile.image.field.name,
        ]

    def clean(self):
        cleaned_data = super().clean()
        email = cleaned_data.get("email")

        normalized_email = (
            django.contrib.auth.models.User.objects.normalize_email(email)
        )
        cleaned_data["email"] = normalized_email

        return cleaned_data


class UserEditForm(django.contrib.auth.forms.UserChangeForm):
    password = None

    class Meta(django.contrib.auth.forms.UserChangeForm.Meta):
        model = users.models.ProxyUser

        fields = [
            django.contrib.auth.models.User.first_name.field.name,
            django.contrib.auth.models.User.last_name.field.name,
            django.contrib.auth.models.User.email.field.name,
        ]
