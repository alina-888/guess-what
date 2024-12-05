# Online game TraiceIt

[![pipeline status](https://gitlab.crja72.ru/django/2024/autumn/course/projects/team-12/badges/main/pipeline.svg)](https://gitlab.crja72.ru/django/2024/autumn/course/projects/team-12/-/commits/main)

### README.md
- en [English](README.md)
- ru [Русский](README.ru.md)

## Project launch in DEV mode

1. Make sure that you have a Python version 3.9 or higher.

2. Clon the repository:

   ```bash
   git clone https://gitlab.crja72.ru/django/2024/autumn/course/projects/team-12.git
   cd team-12
   ```

3. Create a virtual environment and activate it:

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

4. Set the necessary dependencies:
   To install prodal dependencies, perform:

   ```bash
   pip install -r requirements/prod.txt
   ```

   To install dependencies for testing (optionally), follow::

   ```bash
   pip install -r requirements/test.txt
   ```

   To install dependencies for development (optionally), follow:

   ```bash
   pip install -r requirements/dev.txt
   ```

5. Copy the file `.env.example` in` .env`, if necessary, edit the values of the variables:

   ```bash
   cp .env.example .env
   ```

   For example:

   ```plaintext
   DJANGO_DEBUG=True
   DJANGO_SECRET_KEY=simple_secret_key
   DJANGO_ALLOWED_HOSTS=127.0.0.1 localhost
   ```

6. Go to the traceit directory:

   ```bash
   cd traceit
   ```

7. Apply migrations:

   ```bash
   python3 manage.py migrate
   ```

8. Create a user for admin panel.

To create a superpower (administrator), follow the next command and follow the instructions:

```bash
python3 manage.py createsuperuser
```

9. Run the development server:

```bash
python3 manage.py runserver
```

10. Entrance to the administrator panel.

After starting the server, you can enter the admin panel at the address:

```plaintext
http://127.0.0.1:8000/admin/
```

Use the login and password you created.
