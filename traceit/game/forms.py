import django

import game.models

__all__ = []


class CreateLobbyForm(django.forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    class Meta:
        model = game.models.Lobby
        fields = ("player_count", "round_time")
        player_count_field = game.models.Lobby.player_count.field.name
        round_time_field = game.models.Lobby.round_time.field.name
        widgets = {
            player_count_field: django.forms.NumberInput(
                attrs={
                    "min": 2,
                    "max": 10,
                    "value": 2,
                },
            ),
            round_time_field: django.forms.NumberInput(
                attrs={
                    "min": 60,
                    "max": 600,
                    "value": 60,
                },
            ),
        }
