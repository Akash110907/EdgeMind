# EdgeMind Python Chatbot

This folder contains the current laptop-side Streamlit chat interface and the HTTP client helper intended for later ESP32-S3 integration.

## Current implementation

- `app.py`: Streamlit chat UI with a small rule-based response function.
- `app_backup.py`: earlier backup of the chat interface.
- `esp32_client.py`: HTTP helper functions that call `GET /health` and `POST /infer` on a device URL.
- `requirements.txt`: Python runtime dependencies.

## Setup (Windows PowerShell)

From the repository root:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r software/chatbot/requirements.txt
streamlit run software/chatbot/app.py
```

If PowerShell blocks virtual-environment activation, use the environment's Python directly:

```powershell
.\.venv\Scripts\python.exe -m pip install -r software/chatbot/requirements.txt
.\.venv\Scripts\python.exe -m streamlit run software/chatbot/app.py
```

## Current limitations

- The response engine is rule-based; it is not a generative language model.
- The chat interface does not currently invoke an on-device AI model.
- `esp32_client.py` expects `/health` and `/infer` endpoints. The checked-in ESP32 firmware does not currently implement those endpoints; it currently sends a result to the configured server's `/result` endpoint.
- Physical-device communication has not been verified as part of this Python package.

Do not describe these planned integrations as completed until they have been implemented and tested.

## Laptop-side ESP32 result receiver

The firmware currently sends `POST /result` requests to the laptop. The receiver now provides that endpoint:

```powershell
python software/chatbot/esp32_receiver.py
```

The server listens on port `5000` on the laptop. Configure the firmware's local `secrets.h` with the laptop's LAN IP, for example `http://192.168.1.20:5000/result`. The laptop and ESP32 must be on the same trusted Wi-Fi network. Do not expose this development server to the public internet.

Available routes:
- `GET /health`: receiver health.
- `POST /result`: accept the firmware JSON payload containing `device` and `result`.
- `GET /latest`: retrieve the latest in-memory result.

The latest result is held in memory and is lost when the receiver restarts. This receiver handles firmware-to-laptop results; it does not implement the separate laptop-to-device `/infer` request path.
