import django

import game.models

__all__ = []


class CreateLobbyForm(django.forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["round_time"].widget = django.forms.NumberInput(
            attrs={
                "min": 60,
                "max": 600,
                "value": 60,
            },
        )
        self.fields["player_count"].widget = django.forms.NumberInput(
            attrs={
                "min": 2,
                "max": 10,
                "value": 2,
            },
        )

    class Meta:
        model = game.models.Lobby
        fields = ["player_count", "round_time"]
