# EdgeMind Software Architecture

## 1. Purpose

EdgeMind is being developed around an ESP32-S3 edge-processing device. This document separates the repository's verified current implementation from planned capabilities so that project reports do not overstate progress.

## 2. Current implementation (repository inspection)

### Laptop side

- A Streamlit application provides a chat interface.
- Its response function uses fixed rules and keyword matching.
- `esp32_client.py` contains HTTP helper functions for `GET /health` and `POST /infer`.
- The Streamlit app does not currently call those helper functions.

### ESP32-S3 side

- The firmware contains an I2S microphone capture baseline.
- Audio samples are converted into a 16-bit PCM buffer.
- `runInference()` currently calculates average absolute sample amplitude and returns `sound_detected` or `silence`.
- This threshold operation is a placeholder, not machine-learning inference.
- The firmware posts a JSON result to `SERVER_URL` and does not currently expose `/health` or `/infer` HTTP endpoints.

## 3. Current firmware data flow

```text
INMP441 microphone
        |
        | I2S audio frames
        v
ESP32-S3 audio capture
        |
        v
PCM conversion
        |
        v
Amplitude-threshold placeholder
        |
        | sound_detected / silence
        v
HTTP POST to configured server /result
```

## 4. Planned architecture (not yet implemented)

```text
Laptop / phone input --------------------+
                                         |
Microphone -> ESP32-S3 audio frontend -> on-device model
                                         |
                                         v
                              prediction / device response
                                         |
                              Wi-Fi or Bluetooth transport
                                         v
                                laptop / phone interface
```

The final transport direction and API contract must be agreed before implementation. The existing Python HTTP helper and current firmware use different endpoint responsibilities.

## 5. Model integration contract

Before integrating a model, document and verify:

1. Intended task and class labels.
2. Dataset source, license, and train/validation/test split.
3. Audio sample rate, window length, and preprocessing/frontend.
4. Model input and output tensor shapes and data types.
5. Quantization parameters, required operators, and model license.
6. Flash, RAM, and inference-latency measurements on the target ESP32-S3.

The model frontend must match the selected model. Do not feed raw PCM directly to a model that expects extracted audio features.

## 6. Engineering constraints

- Keep credentials in a local `secrets.h` file; commit only `secrets.h.example`.
- Do not commit virtual environments, local `.env` files, credentials, or generated model binaries unless intentionally reviewed.
- Label each feature as implemented, in progress, planned, or hardware-verified.
- Hardware-dependent claims require a recorded test on the actual target board.
