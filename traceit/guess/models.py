from django.contrib.auth.models import User
from django.db import models

from game.models import Game, Task


class Guess(models.Model):
    game = models.ForeignKey(
        Game,
        verbose_name="Game",
        on_delete=models.CASCADE,
    )
    task = models.ForeignKey(
        Task,
        verbose_name="Task",
        on_delete=models.CASCADE,
    )
    author = models.ForeignKey(
        User,
        verbose_name="Author",
        on_delete=models.CASCADE,
    )
    text = models.CharField(verbose_name="Text", max_length=255)

    def __str__(self):
        return (
            f"{self.author.username}"
            f" guessed {self.text} "
            f"in game {self.game.code}"
        )

    class Meta:
        verbose_name = "Guess"
        verbose_name_plural = "Guesses"


class Vote(models.Model):
    game = models.ForeignKey(
        Game,
        verbose_name="Game",
        on_delete=models.CASCADE,
    )
    task = models.ForeignKey(
        Task,
        verbose_name="Task",
        on_delete=models.CASCADE,
    )
    voter = models.ForeignKey(
        User,
        verbose_name="Voter",
        on_delete=models.CASCADE,
    )
    is_finished = models.BooleanField(
        verbose_name="Is finished",
        default=False,
    )
    guess = models.ForeignKey(
        Guess,
        verbose_name="Guess",
        related_name="votes",
        related_query_name="votes",
        on_delete=models.CASCADE,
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
