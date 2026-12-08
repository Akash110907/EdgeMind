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
