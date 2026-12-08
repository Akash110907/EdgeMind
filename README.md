# EdgeMind — ESP32-S3 Edge Processing Prototype

Vishvakarma Awards 2026–27 submission · App ID: **VK26-IITI-AHM-0463**

**Team:** Akash S · Pranov Bhalaji AV · SenthilKumaran J

## Overview

EdgeMind is a planned ESP32-S3 device for on-device audio analysis. The current firmware is an early prototype: it captures audio, applies a simple amplitude threshold, and sends a status string to a configured HTTP endpoint over Wi-Fi.

**Important status note:** the current `runInference()` function is an amplitude-threshold placeholder. It is **not machine-learning inference**, does not classify sound events, and must not be presented as a trained TinyML model. Phone/laptop-to-device text or voice input is not implemented. Physical hardware and end-to-end operation are not claimed as verified.

## Current and planned data flow

```text
CURRENT
Microphone -> ESP32-S3 audio capture -> amplitude threshold
          -> "sound_detected" / "silence" -> HTTP POST to receiver

PLANNED (not implemented)
Laptop/phone input -> ESP32-S3 -> on-device TinyML model
                    -> prediction returned to application
```

## Software development status

The repository contains:
- A Streamlit laptop-side chat demonstration with a deterministic rule-based response engine.
- A Flask receiver for firmware result posts.
- A Python HTTP client helper for a future device endpoint.
- WAV metadata manifest and validation tools in `software/dataset_tools/`.
- Unit tests and GitHub Actions CI.
- Architecture, model-development, pre-hardware and hardware-integration planning documents.

A trained audio classifier, MFCC pipeline, TensorFlow Lite model, TensorFlow Lite Micro deployment and physical ESP32-S3 validation are **not yet implemented**.

## Repository layout

```text
firmware/EdgeMind_ESP32S3/
software/chatbot/
software/dataset_tools/
model/
data/audio/
tests/
docs/
```

## Run the laptop software

From the repository root in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r software/chatbot/requirements.txt
streamlit run software/chatbot/app.py
```

Run automated tests:

```powershell
python -m unittest discover -s tests -v
```

Dataset metadata tools:

```powershell
python -m software.dataset_tools.build_manifest data/audio --output artifacts/dataset_manifest.csv
python -m software.dataset_tools.validate_dataset data/audio
```

These dataset tools inspect WAV metadata only. They do not download, record, resample, preprocess, label, train or infer.

## Model-development plan

The first demonstrator should be a compact audio event classifier, not an unrestricted conversational assistant. Candidate labels and the input contract remain provisional until approved by the team. See [model development guidance](model/README.md) and [the draft model specification](docs/model-development-spec.md).

Do not make safety-critical claims based on classifier output. Evaluation must include per-class precision/recall, confusion matrix and false-trigger behavior. Desktop model results and actual board measurements must be reported separately.

## Security and data handling

- Keep credentials in local, ignored configuration files; never commit real passwords or tokens.
- Do not commit private recordings or model binaries without documented permission, provenance and review.
- The prototype HTTP receiver is plain HTTP and should only be used on a trusted local network.
- See [SECURITY.md](SECURITY.md) and [CONTRIBUTING.md](CONTRIBUTING.md).

## Current limitations

- The chatbot is rule-based, not generative AI.
- Firmware inference is an amplitude threshold, not TinyML.
- The laptop-to-device `/infer` path is not implemented by the current firmware.
- No physical microphone, Wi-Fi, latency, RAM, flash or model-accuracy test is claimed.
- Candidate sound classes and model settings still require team approval.

See the [development roadmap](docs/development-roadmap.md), [software architecture](docs/software-architecture.md), [pre-hardware checklist](docs/pre-hardware-checklist.md), [hardware integration test plan](docs/hardware-integration-test-plan.md), and [testing guide](docs/testing.md).
