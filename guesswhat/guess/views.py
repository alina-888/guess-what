import http
import json

import django.conf
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Count
from django.http import JsonResponse
from django.shortcuts import render
from django.views import View

from game.models import Game, Task
from guess.models import Guess, Vote

DEBUG = django.conf.settings.DEBUG


class GuessView(LoginRequiredMixin, View):
    def get(self, request, code):
        debug = DEBUG
        task = Task.get_current_guessed_task(code)
        game = django.shortcuts.get_object_or_404(Game, code=code)
        is_finished = bool(
            Vote.objects.filter(
                task=task,
                game__code=code,
                voter=request.user,
            )
            .values_list("is_finished", flat=True)
            .first()
            or False,
        )

        if task is None:
            task = get_next_task(code)
            if task is None:
                return django.shortcuts.redirect("game:game-play", code=code)

            task.status = Task.TaskStatus.NOW_GUESS
            task.save()

        # TODO check if voting is over timer or everyone voted - done?
        context = {
            "debug": debug,
            "user": request.user,
            "code": code,
            "task": task,
            "game": game,
            "is_finished": is_finished,
        }

        return render(request, "guess/guess.html", context)

    # def post(self, request, code):
    #     task = Task.get_current_guessed_task(code)
    #
    #     if task is not None:
    #         # TODO check if voting is over timer or number of votes
    #         task.status = Task.TaskStatus.VOTING
    #         task.save()
    #
    #     # assign next guessed task
    #     task = get_next_task(code)
    #     task.status = Task.TaskStatus.NOW_GUESS
    #     task.save()
    #
    #     return render(
    #         request,
    #         "guess/guess.html",
    #         {"user": request.user, "code": code},
    #     )


@login_required
def submit_new_guess(request, code):
    # add new guess
    if request.method == "POST":
        try:
            task = Task.get_current_guessed_task(code)
            if not task:
                return JsonResponse(
                    {"error": "Task not found"},
                    status=http.HTTPStatus.NOT_FOUND,
                )

            data = json.loads(request.body)  # Parse JSON data
            guess_text = data.get("guess", "").strip()
            if not guess_text:
                return JsonResponse(
                    {"error": "Guess text is required"},
                    status=http.HTTPStatus.BAD_REQUEST,
                )

            # TODO: remove debug condition if not needed
            if DEBUG or (
                not task.artist1 == request.user
                and not task.artist2 == request.user
            ):
                if not Guess.objects.filter(
                    task=task,
                    text=guess_text,
                ).exists():
                    guess = Guess.objects.create(
                        game=task.game,
                        task=task,
                        author=request.user,
                        text=guess_text,
                    )
                    guess.save()
            # return guesses
            return get_guesses(request, code, task)
        except Exception as e:
            return JsonResponse(
                {"error": str(e)},
                status=http.HTTPStatus.INTERNAL_SERVER_ERROR,
            )

    return JsonResponse(
        {"error": "Invalid request method"},
        status=http.HTTPStatus.METHOD_NOT_ALLOWED,
    )


@login_required
def get_guesses(request, code, task=None):
    # task is None when we call it from fetch request
    if task is None:  # Parse JSON data
        task_id = request.GET.get("task_id", "").strip()
        task = Task.get_current_guessed_task(code)
        if task is None or task_id != str(task.id):
            return JsonResponse(
                {"message": "refresh page"},
                status=http.HTTPStatus.OK,
            )

    guess_list = (
        Guess.objects.filter(game__code=code)
        .filter(task=task)
        .annotate(number_votes=Count("votes"))
        .values("id", "text", "number_votes")
    )

    return JsonResponse(list(guess_list), safe=False)


def get_next_task(code):
    return Task.objects.filter(
        game__code=code,
        status=Task.TaskStatus.BEFORE_GUESS,
    ).first()


@login_required
def vote(request, code):
    # add new vote
    if request.method == "POST":
        try:
            task = Task.get_current_guessed_task(code)

            if not task:
                return JsonResponse({"error": "Task not found"}, status=404)

            # TODO: remove debug condition if not needed
            if not DEBUG:
                if (
                    task.artist1 == request.user
                    or task.artist2 == request.user
                ):
                    return JsonResponse(
                        {"error": "Artists cannot vote"},
                        status=http.HTTPStatus.OK,
                    )

            data = json.loads(request.body)  # Parse JSON data
            guess_id = str(data.get("guess_id", "")).strip()
            if not guess_id:
                return JsonResponse(
                    {"error": "Guess id is required"},
                    status=http.HTTPStatus.BAD_REQUEST,
                )

            guess = Guess.objects.filter(task=task, id=guess_id).first()
            if not guess:
                return JsonResponse(
                    {"error": "Guess not found"},
                    status=http.HTTPStatus.NOT_FOUND,
                )

            if Vote.objects.filter(task=task, voter=request.user).exists():
                return JsonResponse(
                    {"error": "User already voted for this task"},
                    status=http.HTTPStatus.BAD_REQUEST,
                )

            vote = Vote.objects.create(
                game=task.game,
                task=task,
                voter=request.user,
                guess=guess,
            )
            vote.save()

            # return guesses
            return get_guesses(request, code, task)
        except Exception as e:
            return JsonResponse(
                {"error": str(e)},
                status=http.HTTPStatus.INTERNAL_SERVER_ERROR,
            )

    return JsonResponse(
        {"error": "Invalid request method"},
        status=http.HTTPStatus.METHOD_NOT_ALLOWED,
    )


@login_required
def finish(request, code):
    task = Task.get_current_guessed_task(code)

    if task:
        vote = Vote.objects.filter(
            game__code=code,
            task=task,
            voter=request.user,
        ).first()
        if not vote:
            Vote.objects.create(
                game=task.game,
                task=task,
                voter=request.user,
                guess=None,
                is_finished=True,
            )
        else:
            vote.is_finished = True
            vote.save()

        everyone_voted = check_voting_status(request.user, code, task)
        if everyone_voted:
            task.status = Task.TaskStatus.VOTING
            task.save()
            new_task = get_next_task(code)
            if new_task is not None:
                new_task.status = Task.TaskStatus.NOW_GUESS
                new_task.save()
            else:
                game = Game.objects.filter(code=code).first()
                game.status = Game.GameStatus.DONE
                game.save()

        return JsonResponse({"data": "ok"}, status=http.HTTPStatus.OK)

    return JsonResponse(
        {"error": "Task not found"},
        status=http.HTTPStatus.NOT_FOUND,
    )


def check_voting_status(user, code, task):
    players_count = Game.objects.filter(code=code).first().players.count()
    if DEBUG:
        votes_list = Vote.objects.filter(
            game__code=code,
            task=task,
            is_finished=True,
        ).count()
    else:
        players_count -= 2
        votes_list = (
            Vote.objects.filter(
                game__code=code,
                task=task,
                is_finished=True,
            )
            .exclude(voter=task.artist1)
            .exclude(voter=task.artist2)
        ).count()

    everyone_voted = False
    if votes_list == players_count:
        everyone_voted = True

    return everyone_voted
