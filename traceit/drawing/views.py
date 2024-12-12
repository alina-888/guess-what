import django.shortcuts
import django.views

import game.models as game_models

import game.words as words


__all__ = []




class DrawView(django.views.generic.TemplateView):
    template_name = "drawing/drawing.html"
    # TODO populate context with game data
    # if first_phase:
    # task1
    # else
    # task2 + drawing I

    def get(self, request, code):
        game = django.shortcuts.get_object_or_404(game_models.Game, code=code)

        game.status = game_models.Game.GameStatus.DRAWING1

        # Получаем всех игроков игры
        players = list(game.players.all())  # Предположим, у вас есть связанная модель игроков

        # Проверка, достаточно ли игроков для создания задач

        if not game.tasks.exists():
            # Получаем список всех игроков
            players = list(game.players.all())

            # Проверяем, достаточно ли игроков для создания задач
            if len(players) < 2:
                raise ValueError("Недостаточно игроков для создания задач")

            # Создаем задачи для пар игроков
            tasks = []
            for i in range(len(players)):
                artist1 = players[i]
                artist2 = players[(i + 1) % len(players)]  # Цикличный выбор следующего игрока

                phrase = words.generate_phrase()

                task = game_models.Task(
                    game=game,
                    adjective=phrase["adjective"],
                    noun=phrase["noun"],
                    artist1=artist1,
                    artist2=artist2,
                )
                tasks.append(task)

            # Сохраняем задачи в базе данных
            game_models.Task.objects.bulk_create(tasks)

        if game.status == game_models.Game.GameStatus.DRAWING1:
            task = game.tasks.get(artist1=request.user)
            return django.shortcuts.render(
                request,
                self.template_name,
                {"game": game, "task": task},
            )

        elif game.status == game_models.Game.GameStatus.DRAWING2:
            task = game.tasks.get(artist2=request.user)
        else:
            return django.shortcuts.HttpResponseRedirect(f"/game/lobby/{game.code}/")

        context = {
            "game": game,
            "task": task,
        }

        return django.shortcuts.render(request, self.template_name, context)

    def post(self, request, *args, **kwargs):
        game = django.shortcuts.get_object_or_404(game.models.Game, code=kwargs["code"])
        if game.status == game.models.STATUS_CHOICES.drawing1:
            task = game.tasks.get(artist1=request.user)
            task.drawing1 = request.FILES["drawing"]
            # TODO add artist1_finished
            task.save()

        elif game.status == game.models.STATUS_CHOICES.drawing2:
            task = game.tasks.get(artist2=request.user)
            task.drawing2 = request.FILES["drawing"]
            # TODO add artist2_finished
            task.save()

        return django.shortcuts.HttpResponseRedirect(f"/game/lobby/{game.code}/")
