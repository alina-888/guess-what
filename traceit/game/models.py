import uuid

import django.contrib.auth.models
import django.db

__all__ = []

STATUS_CHOICES = [
    ("not_started", "Not started"),
    ("drawing1", "Drawing 1"),
    ("drawing2", "Drawing 2"),
    ("guessing", "Guessing"),
    ("voting", "Voting"),
    ("done", "Done"),
]


class Game(django.db.models.Model):
    def is_lobby_full(self):
        return self.players.count() >= self.player_count

    code = django.db.models.UUIDField(
        verbose_name="uuid",
        default=uuid.uuid4,
        editable=False,
        unique=True,
    )
    created_on = django.db.models.DateTimeField(
        verbose_name="creation date",
        auto_now_add=True,
        null=True,
    )
    host_name = django.db.models.ForeignKey(
        django.contrib.auth.models.User,
        on_delete=django.db.models.CASCADE,
        related_name="hosted_games",
        verbose_name="host",
    )
    players = django.db.models.ManyToManyField(
        django.contrib.auth.models.User,
        related_name="joined_games",
        verbose_name="players",
    )
    round_time = django.db.models.IntegerField(
        verbose_name="time of the game",
        default=60,
    )
    status = django.db.models.CharField(
        verbose_name="game status",
        max_length=15,
        choices=STATUS_CHOICES,
        default="not_started",
    )
    player_count = django.db.models.PositiveIntegerField(
        verbose_name="player count",
        default=2,
    )

    class Meta:
        verbose_name = "game"
        verbose_name_plural = "games"

    def __str__(self):
        return self.name[:25]
