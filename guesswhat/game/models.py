import uuid

import django.contrib.auth.models
import django.core.exceptions
import django.db

__all__ = []


class Game(django.db.models.Model):
    class GameStatus(django.db.models.TextChoices):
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
            raise django.core.exceptions.ValidationError(
                {"player_count": "Player count must be between 2 and 10."},
            )

        if not (60 <= self.round_time <= 600):
            raise django.core.exceptions.ValidationError(
                {"round_time": "Round time must be between 60 and 600."},
            )

    code = django.db.models.UUIDField(
        verbose_name="UUID",
        default=uuid.uuid4,
        editable=False,
        unique=True,
    )
    created_on = django.db.models.DateTimeField(
        verbose_name="Creation date",
        auto_now_add=True,
    )
    host = django.db.models.ForeignKey(
        django.contrib.auth.models.User,
        on_delete=django.db.models.CASCADE,
        related_name="hosted_games",
        verbose_name="Host",
    )
    players = django.db.models.ManyToManyField(
        django.contrib.auth.models.User,
        related_name="joined_games",
        verbose_name="Players",
    )
    round_time = django.db.models.PositiveIntegerField(
        verbose_name="Round time (seconds)",
        default=60,
    )
    status = django.db.models.CharField(
        verbose_name="Game status",
        max_length=2,
        choices=GameStatus.choices,
        default=GameStatus.NOT_STARTED,
    )
    player_count = django.db.models.PositiveIntegerField(
        verbose_name="Player count",
        default=2,
    )
    is_public = django.db.models.BooleanField(
        verbose_name="Is public",
        default=False,
    )
    created_on = django.db.models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Game"
        verbose_name_plural = "Games"

    def __str__(self):
        return str(self.code)


class Task(django.db.models.Model):
    class TaskStatus(django.db.models.TextChoices):
        BEFORE_GUESS = "BEFORE", "Before guess"
        NOW_GUESS = "NOW", "Now guess"
        VOTING = "VOTE", "Voting"
        DONE = "DONE", "Done"

    game = django.db.models.ForeignKey(
        Game,
        on_delete=django.db.models.CASCADE,
        related_name="tasks",
        verbose_name="Game",
    )
    noun = django.db.models.CharField(
        verbose_name="Noun",
        max_length=50,
    )
    adjective = django.db.models.CharField(
        verbose_name="Adjective",
        max_length=50,
    )
    drawing1 = django.db.models.ImageField(
        verbose_name="Drawing 1",
        null=True,
        blank=True,
    )
    drawing2 = django.db.models.ImageField(
        verbose_name="Drawing 2",
        null=True,
        blank=True,
    )
    artist1 = django.db.models.ForeignKey(
        django.contrib.auth.models.User,
        on_delete=django.db.models.CASCADE,
        related_name="task1",
        verbose_name="Artist 1",
    )
    artist2 = django.db.models.ForeignKey(
        django.contrib.auth.models.User,
        on_delete=django.db.models.CASCADE,
        related_name="task2",
        verbose_name="Artist 2",
    )
    artist1_finished = django.db.models.BooleanField(default=False)
    artist2_finished = django.db.models.BooleanField(default=False)
    is_published = django.db.models.BooleanField(
        default=False,
        verbose_name="Опубликовано",
        help_text="Флаг, показывающий, опубликован ли результат",
    )

    status = django.db.models.CharField(
        verbose_name="Task status",
        max_length=6,
        choices=TaskStatus.choices,
        default=TaskStatus.BEFORE_GUESS,
    )

    class Meta:
        verbose_name = "Task"
        verbose_name_plural = "Tasks"

    def __str__(self):
        return f"Task: {self.noun} - {self.adjective}"

    @staticmethod
    def get_current_guessed_task(code):
        return Task.objects.filter(
            game__code=code,
            status=Task.TaskStatus.NOW_GUESS,
        ).first()
