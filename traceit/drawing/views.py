import asyncio
import threading

import django.http
import django.shortcuts
import django.views

import game.models as game_models
import game.words as words

__all__ = []

class DrawView(django.views.generic.TemplateView):
    template_name = "drawing/drawing.html"

    def get(self, request, code):
        game = django.shortcuts.get_object_or_404(game_models.Game, code=code)

        players = list(game.players.all())

        if not game.tasks.exists():
            if len(players) < 2:
                raise ValueError("Too few players")

            tasks = []
            for i in range(len(players)):
                artist1 = players[i]
                artist2 = players[(i + 1) % len(players)]
                phrase = words.generate_phrase()

                task = game_models.Task(
                    game=game,
                    adjective=phrase["adjective"],
                    noun=phrase["noun"],
                    artist1=artist1,
                    artist2=artist2,
                )
                tasks.append(task)

            game_models.Task.objects.bulk_create(tasks)

        # Запускаем таймер на 30 секунд, если статус DRAWING1
        if game.status == game_models.Game.GameStatus.DRAWING1:
            self.start_timer(game)
            task = game.tasks.get(artist1=request.user)
            return django.shortcuts.render(
                request,
                self.template_name,
                {"game": game, "task": task},
            )

        if game.status == game_models.Game.GameStatus.DRAWING2:
            return django.shortcuts.HttpResponse("STATUS CHANGED TO D2!!!")

        return django.shortcuts.HttpResponseRedirect(
            f"/game/lobby/{game.code}/"
        )

    def post(self, request, code):
        game = django.shortcuts.get_object_or_404(game_models.Game, code=code)
        if game.status == game_models.Game.GameStatus.DRAWING1:
            task = game.tasks.get(artist1=request.user)
            task.drawing1 = request.FILES["drawing"]
            task.artist1_finished = True
            task.save()

        if game.status == game_models.Game.GameStatus.DRAWING2:
            task = game.tasks.get(artist2=request.user)
            task.drawing2 = request.FILES["drawing"]
            task.artist2_finished = True
            task.save()

        return django.shortcuts.HttpResponseRedirect(
            f"/game/lobby/{game.code}/"
        )

    @staticmethod
    def start_timer(game):
        """
        Запускает асинхронный таймер на 30 секунд.
        """
        def timer():
            asyncio.run(asyncio.sleep(30))  # Ждём 30 секунд
            game.refresh_from_db()
            if game.status == game_models.Game.GameStatus.DRAWING1:
                game.tasks.update(artist1_finished=True)  # Пометить всех как готовых
                game.status = game_models.Game.GameStatus.DRAWING2  # Переход к следующему этапу
                game.save()

        # Запуск таймера в отдельном потоке, чтобы не блокировать запросы
        threading.Thread(target=timer).start()


def get_task_data(request, code):
    game = django.shortcuts.get_object_or_404(game_models.Game, code=code)

    is_artists_ready = False
    
    if not game.tasks.filter(artist1_finished=False).exists():
        game.status = game_models.Game.GameStatus.DRAWING2
        game.save()
        is_artists_ready = True

    if (
        game.status == game_models.Game.GameStatus.DRAWING2
        and not game.tasks.filter(artist2_finished=False).exists()
    ):
        is_artists_ready = True

    return django.http.JsonResponse(
        {
            "is_artists_ready": is_artists_ready,
        },
    )
