import sys
import unittest
from pathlib import Path
from unittest.mock import patch

CHATBOT_DIR = Path(__file__).resolve().parents[1] / "software" / "chatbot"
sys.path.insert(0, str(CHATBOT_DIR))

from chatbot_engine import chatbot_response


class ChatbotResponseTests(unittest.TestCase):
    def test_greeting_is_case_insensitive(self):
        self.assertEqual(
            chatbot_response("  HeLLo  "),
            "Hello! I am EdgeMind. How can I help you?",
        )

    def test_name_command_describes_local_demo(self):
        self.assertEqual(
            chatbot_response("What is your name?"),
            "I am the EdgeMind local demo.",
        )

    def test_time_command_uses_clock(self):
        with patch("chatbot_engine.datetime") as mocked_datetime:
            mocked_datetime.now.return_value.strftime.return_value = "12:34:56"
            self.assertEqual(chatbot_response("show time"), "Current time: 12:34:56")

    def test_date_command_uses_clock(self):
        with patch("chatbot_engine.datetime") as mocked_datetime:
            mocked_datetime.now.return_value.strftime.return_value = "08-12-2026"
            self.assertEqual(chatbot_response("what is the date"), "Today's date: 08-12-2026")

    def test_help_command(self):
        self.assertIn("- Hello", chatbot_response("help"))

    def test_bye_command(self):
        self.assertEqual(
            chatbot_response("bye"), "Goodbye! Thank you for using EdgeMind."
        )

    def test_thanks_command(self):
        self.assertEqual(chatbot_response("thank you"), "You're welcome! Happy to help.")

    def test_unknown_command_states_limitation(self):
        answer = chatbot_response("explain quantum physics")
        self.assertIn("rule-based demo", answer)
        self.assertIn("TinyML are not integrated", answer)

    def test_non_string_input_is_rejected(self):
        with self.assertRaises(TypeError):
            chatbot_response(None)


if __name__ == "__main__":
    unittest.main()
