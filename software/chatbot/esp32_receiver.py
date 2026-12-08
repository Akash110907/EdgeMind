"""Laptop-side HTTP receiver for results posted by the ESP32-S3 firmware.

Prototype server only. Use on a trusted local network; plain HTTP is unencrypted.
"""
from threading import Lock
from flask import Flask, jsonify, request

app = Flask(__name__)
_latest_result = None
_result_lock = Lock()


@app.get("/health")
def health():
    return jsonify({"status": "ok", "service": "edgemind-laptop-receiver"}), 200


@app.post("/result")
def receive_result():
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        return jsonify({"status": "error", "error": "Expected a JSON object"}), 400

    device = payload.get("device")
    result = payload.get("result")
    if not isinstance(device, str) or not device.strip():
        return jsonify({"status": "error", "error": "'device' must be a non-empty string"}), 400
    if not isinstance(result, str) or not result.strip():
        return jsonify({"status": "error", "error": "'result' must be a non-empty string"}), 400

    global _latest_result
    accepted = {"device": device.strip(), "result": result.strip()}
    with _result_lock:
        _latest_result = accepted

    return jsonify({"status": "accepted", **accepted}), 200


@app.get("/latest")
def latest_result():
    with _result_lock:
        current = _latest_result

    if current is None:
        return jsonify({"status": "empty", "result": None}), 200
    return jsonify({"status": "ok", **current}), 200


if __name__ == "__main__":
    # The ESP32 and laptop must be on the same trusted local network.
    app.run(host="0.0.0.0", port=5000, debug=False)
