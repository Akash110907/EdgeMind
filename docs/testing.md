# EdgeMind Software Test Guide

## Run tests locally (Windows PowerShell)

From the repository root, create and activate a virtual environment, then install the chatbot dependencies:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r software/chatbot/requirements.txt
python -m unittest discover -s tests -v
```

If script activation is restricted by PowerShell, invoke the environment's Python directly:

```powershell
.\.venv\Scripts\python.exe -m pip install -r software/chatbot/requirements.txt
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

## Current automated coverage

- Rule-based chatbot: greeting, name, time/date formatting, help, goodbye, thanks, fallback, and invalid input type.
- ESP32 HTTP client: successful health check and text request, request failures, and invalid JSON responses.
- Laptop receiver API: health endpoint, valid firmware result payload, latest-result retrieval, non-JSON rejection, and missing-field validation.

The ESP32 client tests mock HTTP responses. They verify laptop-side request construction and error handling only; they do not prove that an ESP32-S3 is connected or that firmware endpoints exist.

## Continuous integration

GitHub Actions runs the unit-test suite for pushes to `main` and `akash/**` branches and for pull requests targeting `main`.

A green CI run means the Python unit tests passed in the configured GitHub Actions environment. It is not a substitute for board-level tests, model-accuracy evaluation, or offline end-to-end validation.

Dataset tooling currently validates WAV metadata only. It does not resample audio, create train/test splits, extract features, train a classifier, or evaluate a model.
