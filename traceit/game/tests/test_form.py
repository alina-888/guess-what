from django.test import TestCase
from game.forms import CreateLobbyForm


class CreateLobbyFormTestCase(TestCase):
    def test_valid_form(self):
        form_data = {
            "player_count": 4,
            "round_time": 120,
        }
        form = CreateLobbyForm(data=form_data)
        self.assertTrue(form.is_valid())

    def test_invalid_player_count(self):
        form_data = {
            "player_count": 1,  # Less than minimum allowed value
            "round_time": 120,
        }
        form = CreateLobbyForm(data=form_data)
        self.assertFalse(form.is_valid())
        self.assertIn("player_count", form.errors)

    def test_invalid_round_time(self):
        form_data = {
            "player_count": 4,
            "round_time": 30,  # Less than minimum allowed value
        }
        form = CreateLobbyForm(data=form_data)
        self.assertFalse(form.is_valid())
        self.assertIn("round_time", form.errors)