from django.db import models
from django.contrib.auth.models import User

from game.models import Game, Task

class Guess(models.Model):
    game = models.ForeignKey(
        Game,
        verbose_name="Game",
        on_delete=models.CASCADE
    )
    task = models.ForeignKey(
        Task,
        verbose_name="Task",
        on_delete=models.CASCADE
    )
    author = models.ForeignKey(
        User,
        verbose_name="Author",
        on_delete=models.CASCADE
    )
    text = models.CharField(
        verbose_name="Text",
        max_length=255
    )

    def __str__(self):
        return f"{self.player.username} guessed {self.guess} in game {self.game.code}"


    class Meta:
        verbose_name = "Guess"
        verbose_name_plural = "Guesses"


class Vote(models.Model):
    game = models.ForeignKey(
        Game,
        verbose_name="Game",
        on_delete=models.CASCADE
    )
    task = models.ForeignKey(
        Task,
        verbose_name="Task",
        on_delete=models.CASCADE
    )
    voter = models.ForeignKey(
        User,
        verbose_name="Voter",
        on_delete=models.CASCADE
    )
    guess = models.ForeignKey(
        Guess,
        verbose_name="Guess",
        related_name="votes",
        related_query_name="votes",
        on_delete=models.CASCADE
    )

    def __str__(self):
        return f"{self.player.username} voted for {self.guess} in game {self.game.code}"


    class Meta:
        verbose_name = "Vote"
        verbose_name_plural = "Votes"