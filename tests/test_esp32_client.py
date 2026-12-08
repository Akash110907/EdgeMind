import sys
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

CHATBOT_DIR = Path(__file__).resolve().parents[1] / "software" / "chatbot"
sys.path.insert(0, str(CHATBOT_DIR))

import esp32_client


class Esp32ClientTests(unittest.TestCase):
    @patch("esp32_client.requests.get")
    def test_check_device_success(self, mocked_get):
        response = Mock()
        response.json.return_value = {"status": "ok"}
        mocked_get.return_value = response

        result = esp32_client.check_device("http://192.0.2.10/")

        mocked_get.assert_called_once_with("http://192.0.2.10/health", timeout=3)
        self.assertEqual(result, {"status": "ok"})

    @patch("esp32_client.requests.get")
    def test_check_device_request_error(self, mocked_get):
        mocked_get.side_effect = esp32_client.requests.Timeout("timed out")

        result = esp32_client.check_device("http://192.0.2.10")

        self.assertEqual(result["status"], "disconnected")
        self.assertIn("timed out", result["error"])

    @patch("esp32_client.requests.get")
    def test_check_device_invalid_json(self, mocked_get):
        response = Mock()
        response.json.side_effect = ValueError("bad JSON")
        mocked_get.return_value = response

        result = esp32_client.check_device("http://192.0.2.10")

        self.assertEqual(result, {"status": "error", "error": "Invalid JSON response"})

    @patch("esp32_client.requests.post")
    def test_send_text_success(self, mocked_post):
        response = Mock()
        response.json.return_value = {"status": "accepted"}
        mocked_post.return_value = response

        result = esp32_client.send_text("http://192.0.2.10/", "hello")

        mocked_post.assert_called_once_with(
            "http://192.0.2.10/infer",
            json={"text": "hello"},
            timeout=10,
        )
        self.assertEqual(result, {"status": "accepted"})

    @patch("esp32_client.requests.post")
    def test_send_text_request_error(self, mocked_post):
        mocked_post.side_effect = esp32_client.requests.ConnectionError("offline")

        result = esp32_client.send_text("http://192.0.2.10", "hello")

        self.assertEqual(result["status"], "error")
        self.assertIn("offline", result["error"])

    @patch("esp32_client.requests.post")
    def test_send_text_invalid_json(self, mocked_post):
        response = Mock()
        response.json.side_effect = ValueError("bad JSON")
        mocked_post.return_value = response

        result = esp32_client.send_text("http://192.0.2.10", "hello")

        self.assertEqual(result, {"status": "error", "error": "Invalid JSON response"})


if __name__ == "__main__":
    unittest.main()
