import uuid

import django.contrib.auth.models
import django.db

__all__ = []


class Game(django.db.models.Model):

    class GameStatus(django.db.models.TextChoices):
        NOT_STARTED = (
            "NS",
            "Not started",
        )
        DRAWING1 = (
            "D1",
            "Drawing 1",
        )
        DRAWING2 = (
            "D2",
            "Drawing 2",
        )
        GUESS = (
            "GS",
            "Guessing",
        )
        VOTE = (
            "VT",
            "Voting",
        )
        DONE = (
            "DN",
            "Done",
        )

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
    host = django.db.models.ForeignKey(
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
        max_length=25,
        choices=GameStatus.choices,
        default=GameStatus.NOT_STARTED,
    )
    player_count = django.db.models.PositiveIntegerField(
        verbose_name="player count",
        default=2,
    )

    class Meta:
        verbose_name = "game"
        verbose_name_plural = "games"

    def __str__(self):
        return str(self.code)


class Task(django.db.models.Model):
    game = django.db.models.ForeignKey(
        Game,
        on_delete=django.db.models.CASCADE,
        related_name="tasks",
        verbose_name="game",
    )
    noun = django.db.models.CharField(
        verbose_name="noun",
        max_length=50,
    )
    adjective = django.db.models.CharField(
        verbose_name="adjective",
        max_length=50,
    )
    drawing1 = django.db.models.ImageField(
        verbose_name="drawing",
        null=True,
        blank=True,
    )
    drawing2 = django.db.models.ImageField(
        verbose_name="drawing",
        null=True,
        blank=True,
    )
    artist1 = django.db.models.ForeignKey(
        django.contrib.auth.models.User,
        on_delete=django.db.models.CASCADE,
        related_name="task1",
        verbose_name="artist",
    )
    # TODO add artist1_finished
    artist2 = django.db.models.ForeignKey(
        django.contrib.auth.models.User,
        on_delete=django.db.models.CASCADE,
        related_name="task2",
        verbose_name="artist",
    )

    class Meta:
        verbose_name = "task"
        verbose_name_plural = "tasks"

    def __str__(self):
        return self.task_text[:25]
