import uuid

from django.contrib.auth.models import User
from django.db import models
from django.core.exceptions import ValidationError


class Game(models.Model):
    class GameStatus(models.TextChoices):
        NOT_STARTED = "NS", "Not started"
        DRAWING1 = "D1", "Drawing 1"
        DRAWING2 = "D2", "Drawing 2"
        GUESS = "GS", "Guessing"
        VOTE = "VT", "Voting"
        DONE = "DN", "Done"

    def is_lobby_full(self):
        return self.players.count() == self.player_count

    def clean(self):
        if not (2 <= self.player_count <= 10):
            raise ValidationError(
                {"player_count": "Player count must be between 2 and 10."}
            )
        if not (60 <= self.round_time <= 600):
            raise ValidationError(
                {"round_time": "Round time must be between 60 and 600."}
            )

    code = models.UUIDField(
        verbose_name="UUID",
        default=uuid.uuid4,
        editable=False,
        unique=True,
    )
    created_on = models.DateTimeField(
        verbose_name="Creation date",
        auto_now_add=True,
    )
    host = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="hosted_games",
        verbose_name="Host",
    )
    players = models.ManyToManyField(
        User,
        related_name="joined_games",
        verbose_name="Players",
    )
    round_time = models.PositiveIntegerField(
        verbose_name="Round time (seconds)",
        default=60,
    )
    status = models.CharField(
        verbose_name="Game status",
        max_length=2,
        choices=GameStatus.choices,
        default=GameStatus.NOT_STARTED,
    )
    player_count = models.PositiveIntegerField(
        verbose_name="Player count",
        default=2,
    )

    class Meta:
        verbose_name = "Game"
        verbose_name_plural = "Games"

    def __str__(self):
        return str(self.code)

    def is_lobby_full(self):
        return self.players.count() >= self.player_count


class Task(models.Model):
    game = models.ForeignKey(
        Game,
        on_delete=models.CASCADE,
        related_name="tasks",
        verbose_name="Game",
    )
    noun = models.CharField(
        verbose_name="Noun",
        max_length=50,
    )
    adjective = models.CharField(
        verbose_name="Adjective",
        max_length=50,
    )
    drawing1 = models.ImageField(
        verbose_name="Drawing 1",
        null=True,
        blank=True,
    )
    drawing2 = models.ImageField(
        verbose_name="Drawing 2",
        null=True,
        blank=True,
    )
    artist1 = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="task1",
        verbose_name="Artist 1",
    )
    artist2 = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="task2",
        verbose_name="Artist 2",
    )
    artist1_finished = models.BooleanField(default=False)
    artist2_finished = models.BooleanField(default=False)

    class Meta:
        verbose_name = "Task"
        verbose_name_plural = "Tasks"

    def __str__(self):
        return f"Task: {self.noun} - {self.adjective}"
