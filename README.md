# Guess What? - A Collaborative Drawing Game

**A social multiplayer web game where players split, draw, and reconstruct compound prompts.**  
🏆 *Awarded [3rd Place](https://lms.yandex.ru/certificate/check/?certNumber=2487262148&lastName=%D0%A5%D0%B8%D1%82%D1%91%D0%B2%D0%B0) at the Yandex Lyceum Project Competition.*

---
### **The Game Loop:**
1. **Split Prompt Assignment:** The system generates a compound prompt (e.g., "Angry Toaster"). Player A receives the noun (**Toaster**), while Player B receives the adjective (**Angry**).
2. **Timed Drawing Phase:** Both players draw their respective parts simultaneously on private canvases within a configurable time limit.
3. **The Swap & Reveal:** After the timer expires, the canvases are exchanged. Players see their partner's drawing along with their own part of the prompt.
4. **Voting Phase:** External users (spectators) guess the original combined prompt. To ensure fairness, the artists themselves are restricted from voting.
5. **Final Results:** The original prompt is revealed alongside user guesses and a points-based leaderboard.

---

## 🛠 Technical Stack
* **Backend:** Python, Django
* **Frontend:** JavaScript, HTML, CSS, Bootstrap, Canvas API
* **Database:** SQLite (for development), PostgreSQL (for production)
* **Communication:** AJAX Polling (for real-time state synchronization and countdowns)


[![Pipeline](https://github.com/Atom244/Guess_What/actions/workflows/github-ci.yml/badge.svg)](https://github.com/Atom244/Guess_What/actions/workflows/github-ci.yml)

### README.md
- en [English](README.md)
- ru [Русский](README.ru.md)

## Project launch in DEV mode

1. **Prerequisites**  
   Make sure that you have Python version **3.9** or higher installed.

2. **Clone the repository**  
   ```bash
   git clone git@github.com:alina-888/guess-what.git
   cd guess-what
   ```

3. **Create and activate a virtual environment**

   ```bash
   python3 -m venv venv
   # On macOS/Linux:
   source venv/bin/activate
   # On Windows:
   venv\Scripts\activate
   ```

4. **Install dependencies**
   To install production dependencies:

   ```bash
   pip install -r requirements/prod.txt
   ```

   To install dependencies for testing (optional):

   ```bash
   pip install -r requirements/test.txt
   ```

   To install dependencies for development (optional):

   ```bash
   pip install -r requirements/dev.txt
   ```

5. **Configure environment variables**
   Copy the .env.example file to .env and edit the values if necessary:

   ```bash
   cp .env.example .env
   ```

   Example .env content:

   ```plaintext
   DJANGO_DEBUG=True
   DJANGO_SECRET_KEY=simple_secret_key
   DJANGO_ALLOWED_HOSTS=127.0.0.1 localhost
   ```

6. **Go to the traceit directory**

   ```bash
   cd guesswhat
   ```

7. **Apply migrations**

   ```bash
   python3 manage.py migrate
   ```

8. **Create a superuser**
To access the admin panel, create an administrator account:

```bash
python3 manage.py createsuperuser
```

9. **Run the development server**

```bash
python3 manage.py runserver
```

10. **Access the Admin Panel**
   Once the server is running, you can log in at:

```plaintext
http://127.0.0.1:8000/admin/
```

   Use the login and password you created.
