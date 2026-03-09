import django.contrib.auth.models
import django.db

from game.models import Game, Task

__all__ = []


class Guess(django.db.models.Model):
    game = django.db.models.ForeignKey(
        Game,
        verbose_name="Game",
        on_delete=django.db.models.CASCADE,
    )
    task = django.db.models.ForeignKey(
        Task,
        verbose_name="Task",
        on_delete=django.db.models.CASCADE,
    )
    author = django.db.models.ForeignKey(
        django.contrib.auth.models.User,
        verbose_name="Author",
        on_delete=django.db.models.CASCADE,
    )
    text = django.db.models.CharField(verbose_name="Text", max_length=255)

    def __str__(self):
        return (
            f"{self.author.username}"
            f" guessed {self.text} "
            f"in game {self.game.code}"
        )

    class Meta:
        verbose_name = "Guess"
        verbose_name_plural = "Guesses"


class Vote(django.db.models.Model):
    game = django.db.models.ForeignKey(
        Game,
        verbose_name="Game",
        on_delete=django.db.models.CASCADE,
    )
    task = django.db.models.ForeignKey(
        Task,
        verbose_name="Task",
        on_delete=django.db.models.CASCADE,
    )
    voter = django.db.models.ForeignKey(
        django.contrib.auth.models.User,
        verbose_name="Voter",
        on_delete=django.db.models.CASCADE,
    )
    is_finished = django.db.models.BooleanField(
        verbose_name="Is finished",
        default=False,
    )
    guess = django.db.models.ForeignKey(
        Guess,
        verbose_name="Guess",
        related_name="votes",
        related_query_name="votes",
        on_delete=django.db.models.CASCADE,
        null=True,
        blank=True,
    )

    def __str__(self):
        return (
            f"{self.voter.username}"
            f" voted for {self.guess}"
            f" in game {self.game.code}"
        )

    class Meta:
        verbose_name = "Vote"
        verbose_name_plural = "Votes"
