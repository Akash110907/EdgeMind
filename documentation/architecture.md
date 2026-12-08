# EdgeMind Architecture

## Current prototype
ESP32-S3 I2S audio capture -> amplitude-threshold placeholder -> HTTP POST to the laptop receiver's /result endpoint. The laptop software contains a Streamlit rule-based demo and a Flask result receiver; these are separate functions.

## Target architecture
INMP441 -> ESP32-S3 audio capture -> model-matched preprocessing -> TensorFlow Lite Micro model -> predicted class -> Wi-Fi/BLE result transport -> companion UI.

## Integration gates
Freeze labels and dataset provenance; define the sample rate, frame/window size and feature tensor contract; train/evaluate a compact model; verify operators, quantization, flash and RAM; match embedded preprocessing to training; measure latency and memory on the physical ESP32-S3.

No model accuracy, hardware performance or end-to-end connectivity is claimed until measured and documented.
