# EdgeMind Python Software

Laptop-side Streamlit demo and HTTP utilities for the EdgeMind ESP32-S3 prototype.

## What is implemented

- `app.py`: Streamlit chat UI.
- `chatbot_engine.py`: deterministic rule-based command responses; **not** a generative model.
- `esp32_client.py`: HTTP client for a future device-hosted `GET /health` and `POST /infer` API.
- `esp32_receiver.py`: Flask laptop receiver for firmware `POST /result`, plus `GET /health` and `GET /latest`.
- `requirements.txt`: Python runtime dependencies.

## Windows setup

Run from the repository root:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r software/chatbot/requirements.txt
```

If activation is blocked:

```powershell
.\.venv\Scripts\python.exe -m pip install -r software/chatbot/requirements.txt
.\.venv\Scripts\python.exe -m streamlit run software/chatbot/app.py
```

## Run the UI

```powershell
streamlit run software/chatbot/app.py
```

## Run the laptop result receiver

In a second terminal:

```powershell
python software/chatbot/esp32_receiver.py
```

The receiver listens on port 5000. Configure the firmware's local, untracked `secrets.h` with a URL such as `http://LAPTOP_LAN_IP:5000/result`. The laptop and ESP32 must be on the same trusted LAN. The development server uses plain HTTP; do not expose it to the public internet.

Routes:
- `GET /health` — receiver status.
- `POST /result` — accepts JSON with non-empty `device` and `result` strings.
- `GET /latest` — latest result held in process memory.

## API direction and current integration boundary

The checked-in firmware sends results outward to the laptop's `/result` route. The separate `esp32_client.py` calls `/health` and `/infer` on a device URL; the current firmware does not host those routes. The two directions must not be confused.

## Tests

From the repository root:

```powershell
python -m unittest discover -s tests -v
```

The receiver/client tests use mocks or Flask's test client. They do not prove physical Wi-Fi communication or board operation.

## Current limitations

- No generative language model is included.
- No trained audio model is integrated.
- No TensorFlow Lite Micro inference is implemented.
- No actual ESP32-S3 hardware or microphone test is claimed.
