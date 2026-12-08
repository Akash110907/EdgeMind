import sys
import unittest
from pathlib import Path

CHATBOT_DIR = Path(__file__).resolve().parents[1] / "software" / "chatbot"
sys.path.insert(0, str(CHATBOT_DIR))

import esp32_receiver


class Esp32ReceiverTests(unittest.TestCase):
    def setUp(self):
        self.client = esp32_receiver.app.test_client()
        with esp32_receiver._result_lock:
            esp32_receiver._latest_result = None

    def test_health_endpoint(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["status"], "ok")

    def test_result_endpoint_accepts_firmware_payload(self):
        response = self.client.post(
            "/result",
            json={"device": "edgemind-esp32s3", "result": "sound_detected"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["status"], "accepted")

    def test_latest_endpoint_returns_received_result(self):
        self.client.post(
            "/result",
            json={"device": "edgemind-esp32s3", "result": "silence"},
        )
        response = self.client.get("/latest")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["result"], "silence")

    def test_result_endpoint_rejects_non_json(self):
        response = self.client.post("/result", data="not-json", content_type="text/plain")
        self.assertEqual(response.status_code, 400)

    def test_result_endpoint_rejects_missing_fields(self):
        response = self.client.post("/result", json={"device": "edgemind-esp32s3"})
        self.assertEqual(response.status_code, 400)


if __name__ == "__main__":
    unittest.main()
