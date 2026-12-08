# EdgeMind: Hardware-Independent Completion Checklist

This checklist contains work that can be completed on a laptop before the ESP32-S3 and microphone are available. A checked item must have a committed artifact and reproducible evidence; planning documents are not proof of implementation.

## Repository and software quality
- [ ] Consolidate overlapping draft pull requests after reviewing every changed file.
- [ ] Confirm no credentials, private recordings, or generated secrets are tracked.
- [ ] Pin and document supported Python versions and dependencies.
- [ ] Run the full unit-test suite from a clean virtual environment.
- [ ] Add linting, formatting, and type-checking only after agreeing on tool versions.
- [x] Document setup, run, test, and troubleshooting commands for Windows in the README and testing guide.

## Product definition
- [ ] Freeze the first demonstrator's narrow task and label taxonomy.
- [ ] Define intended users, input conditions, and out-of-scope behavior.
- [ ] Define expected output schema and confidence handling.
- [ ] Document privacy, consent, retention, and dataset licensing.

## Audio data pipeline
- [ ] Choose licensed/consented source datasets and record provenance.
- [ ] Create a class-balanced dataset inventory.
- [ ] Keep train/validation/test splits speaker-independent where possible.
- [ ] Validate WAV sample rate, channels, bit depth, duration, and readability.
- [ ] Add preprocessing and feature-extraction scripts with tests.
- [ ] Prevent leakage between train, validation, and test splits.

## Model development
- [ ] Establish a reproducible training environment and pinned requirements.
- [ ] Train a small baseline classifier.
- [ ] Record dataset version, random seed, configuration, and metrics.
- [ ] Evaluate per-class precision, recall, F1, confusion matrix, and false alarms.
- [ ] Convert to TensorFlow Lite and verify parity against the source model.
- [ ] Measure model file size and estimate RAM/arena requirements.
- [ ] Do not claim ESP32 performance until measured on the actual board.

## Integration preparation
- [ ] Freeze versioned JSON schemas for laptop/ESP32 messages.
- [ ] Document endpoint ownership and request/response examples.
- [ ] Add simulated-device tests for protocol behavior.
- [ ] Define acceptance criteria for offline operation and failure handling.

## Evidence
- [ ] Keep test logs and model evaluation reports.
- [ ] Label simulated tests separately from hardware tests.
- [ ] Record unresolved risks and known limitations in the README.
