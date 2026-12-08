# EdgeMind Software Development Roadmap

This roadmap is based on the current repository contents. It is a planning document; checklist items are not marked complete merely because starter files exist.

## Phase 1 — Reproducible laptop development

- [ ] Install Python and Git on the development laptop.
- [ ] Create a virtual environment.
- [ ] Install `software/chatbot/requirements.txt`.
- [ ] Launch the Streamlit application.
- [ ] Record Python and package versions used for a successful run.
- [x] Add automated tests for the response engine, HTTP client, receiver and dataset metadata tools. GitHub Actions passed for the consolidated PR head before this cleanup update.

## Phase 2 — Define the software interface

- [ ] Decide whether the ESP32-S3 hosts an HTTP server or sends results to a laptop/phone server.
- [ ] Define endpoint paths, HTTP methods, request JSON, response JSON, timeout behavior, and error codes.
- [ ] Align `esp32_client.py` with the agreed interface.
- [ ] Document how the laptop/phone discovers the device on a local network.
- [ ] Test the interface with a local mock server before using hardware.

## Phase 3 — Audio model development

- [ ] Freeze the first sound-event task and class labels.
- [ ] Select a legally usable dataset and document provenance.
- [ ] Define a reproducible train/validation/test split.
- [ ] Implement audio preprocessing and feature extraction.
- [ ] Train a compact baseline model.
- [ ] Evaluate per-class precision, recall, confusion matrix, and false-trigger behavior.
- [ ] Convert and quantize the model if supported by the selected deployment runtime.
- [ ] Record model size and tensor/operator requirements.

## Phase 4 — Embedded inference integration

- [ ] Select a maintained ESP32-S3-compatible TensorFlow Lite Micro integration.
- [ ] Implement the exact frontend expected by the model.
- [ ] Integrate the model and required operators.
- [ ] Verify compilation for the intended ESP32-S3 board configuration.
- [ ] Measure peak RAM, flash use, and inference latency on the board.
- [ ] Test with held-out recordings and document results.

## Phase 5 — End-to-end integration

- [ ] Implement and agree the device communication interface.
- [ ] Connect the laptop/phone UI to the interface.
- [ ] Test disconnected, timeout, malformed-payload, and reconnect cases.
- [ ] Verify offline operation with internet access disabled.
- [ ] Record a repeatable end-to-end demonstration.

## Definition of done

A feature is complete only when its code is committed, its documented test passes, and any hardware-dependent behavior has been verified on the target hardware. A placeholder, mock, or design document must be labeled accordingly.
