import json

import django.conf
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Count
from django.http import JsonResponse
from django.shortcuts import render
from django.views import View

from game.models import Task
from guess.models import Guess, Vote

DEBUG = django.conf.settings.DEBUG


class GuessView(LoginRequiredMixin, View):
    def get(self, request, code):
        debug = DEBUG
        task = Task.get_current_guesses_task(code)
        if task is None:
            task = get_next_task(code)
            task.status = Task.TaskStatus.NOW_GUESS
            task.save()
        # TODO check if voting is over timer or everyone voted
        context = {
            "debug": debug,
            "user": request.user,
            "code": code,
            "task": task,
        }

        return render(request, "guess/guess.html", context)

    def post(self, request, code):
        task = Task.get_current_guesses_task(code)

        if task is not None:
            # TODO check if voting is over timer or number of votes
            task.status = Task.TaskStatus.VOTING
            task.save()

        # assign next guessed task
        task = get_next_task(code)
        task.status = Task.TaskStatus.NOW_GUESS
        task.save()

        return render(
            request,
            "guess/guess.html",
            {"user": request.user, "code": code},
        )


@login_required
def submit_new_guess(request, code):
    # add new guess
    if request.method == "POST":
        try:
            task = Task.get_current_guesses_task(code)
            if not task:
                return JsonResponse({"error": "Task not found"}, status=404)

            data = json.loads(request.body)  # Parse JSON data
            guess_text = data.get("guess", "").strip()
            if not guess_text:
                return JsonResponse(
                    {"error": "Guess text is required"},
                    status=400,
                )

            # TODO: remove debug condition if not needed
            if (
                DEBUG
                or (not task.artist1 == request.user
                and not task.artist2 == request.user)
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
            return JsonResponse({"error": str(e)}, status=500)

    return JsonResponse({"error": "Invalid request method"}, status=405)


@login_required
def get_guesses(request, code, task=None):
    if task is None:
        task = Task.get_current_guesses_task(code)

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
            task = Task.get_current_guesses_task(code)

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
                        status=200,
                    )

            data = json.loads(request.body)  # Parse JSON data
            guess_id = str(data.get("guess_id", "")).strip()
            if not guess_id:
                return JsonResponse(
                    {"error": "Guess id is required"},
                    status=400,
                )

            guess = Guess.objects.filter(task=task, id=guess_id).first()
            if not guess:
                return JsonResponse({"error": "Guess not found"}, status=404)

            if Vote.objects.filter(task=task, voter=request.user).exists():
                return JsonResponse(
                    {"error": "User already voted for this task"},
                    status=400,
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
            return JsonResponse({"error": str(e)}, status=500)

    return JsonResponse({"error": "Invalid request method"}, status=405)
