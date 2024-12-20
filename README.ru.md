# Онлайн-игра TraiceIt

[![pipeline status](https://gitlab.crja72.ru/django/2024/autumn/course/projects/team-12/badges/main/pipeline.svg)](https://gitlab.crja72.ru/django/2024/autumn/course/projects/team-12/-/commits/main)

### README.md
- en [English](README.md)
- ru [Русский](README.ru.md)

## Запуск проекта в dev-режиме

1. Убедитесь, что у вас установлен Python версии 3.9 или выше.

2. Клонируйте репозиторий:

   ```bash
   git clone https://gitlab.crja72.ru/django/2024/autumn/course/projects/team-12.git
   cd team-12
   ```

3. Создайте виртуальное окружение и активируйте его:

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

4. Установите необходимые зависимости:
   Для установки продовых зависимостей выполните:

   ```bash
   pip install -r requirements/prod.txt
   ```

   Для установки зависимостей для тестирования (опционально) выполните:

   ```bash
   pip install -r requirements/test.txt
   ```

   Для установки зависимостей для разработки (опционально) выполните:

   ```bash
   pip install -r requirements/dev.txt
   ```

5. Скопируйте файл `.env.example` в `.env`, если нужно,отредактируйте значения переменных:

   ```bash
   cp .env.example .env
   ```

   Например:

   ```plaintext
   DJANGO_DEBUG=True
   DJANGO_SECRET_KEY=simple_secret_key
   DJANGO_ALLOWED_HOSTS=127.0.0.1 localhost
   ```

6. Перейдите в директорию traceit:

   ```bash
   cd traceit
   ```

7. Примените миграции:

   ```bash
   python3 manage.py migrate
   ```

8. Создайте пользователя для админки.

Для создания суперпользователя (администратора) выполните следующую команду и следуйте инструкциям:

```bash
python3 manage.py createsuperuser
```

9. Запустите сервер разработки:

```bash
python3 manage.py runserver
```

10. Вход в панель администратора.

После запуска сервера вы можете войти в админ-панель по адресу:

```plaintext
http://127.0.0.1:8000/admin/
```

Используйте созданный вами логин и пароль.
