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
    code = django.db.models.UUIDField(
        verbose_name="uuid",
        default=uuid.uuid4,
        editable=False,
        unique=True,
    )
    host_name = django.db.models.ForeignKey(
        django.contrib.auth.models.User,
        on_delete=django.db.models.CASCADE,
        related_name="hosted_games",
        verbose_name="host",
    )
    players = django.db.models.ManyToManyField(
        django.contrib.auth.models.User,
        related_name="games_joined",
        verbose_name="players",
    )
    round_time = django.db.models.IntegerField(
        verbose_name="drawing time",
        default=60,
    )
    status = django.db.models.CharField(
        verbose_name="game status",
        max_length=15,
        choices=STATUS_CHOICES,
        default="not_started",
    )

    class Meta:
        verbose_name = "game"
        verbose_name_plural = "games"

    def __str__(self):
        return str(self.code)


class Lobby(django.db.models.Model):
    code = django.db.models.UUIDField(
        verbose_name="uuid",
        default=uuid.uuid4,
        editable=False,
        unique=True,
    )
    created_on = django.db.models.DateTimeField(
        verbose_name="creation date",
        auto_now_add=True,
    )
    host_name = django.db.models.ForeignKey(
        django.contrib.auth.models.User,
        on_delete=django.db.models.CASCADE,
        related_name="hosted_lobbie",
        verbose_name="host",
    )
    player_count = django.db.models.PositiveIntegerField(
        verbose_name="player count",
        default=2,
    )
    round_time = django.db.models.PositiveIntegerField(
        verbose_name="drawing time",
        default=60,
    )
    status = django.db.models.CharField(
        verbose_name="game status",
        max_length=15,
        choices=STATUS_CHOICES,
        default="not_started",
    )

    def __str__(self):
        return str(self.code)
