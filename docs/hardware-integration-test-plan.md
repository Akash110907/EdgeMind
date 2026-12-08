# EdgeMind Hardware Integration Test Plan

This document defines tests to run only after the ESP32-S3 and microphone are available. It is a plan, not evidence that hardware has been tested.

## Before powering the board
- Verify exact ESP32-S3 board variant, flash/PSRAM capacity, pinout, and USB interface.
- Verify microphone module voltage, I2S pin requirements, and wiring against its datasheet.
- Inspect wiring and power arrangement; avoid connecting signals beyond board/module ratings.

## Firmware bring-up
- Confirm board selection and upload configuration.
- Flash a minimal serial diagnostic sketch.
- Record firmware commit, board variant, toolchain versions, and build output.
- Verify serial logs and reset behavior.

## Microphone acquisition
- Verify I2S initialization and expected sample format.
- Capture a short consented test recording locally.
- Check sample rate, channel count, clipping, silence, and buffer overruns.
- Compare captured samples with the desktop preprocessing pipeline.

## Embedded inference
- Record model hash/version and tensor-arena allocation.
- Verify representative known inputs and unknown/background inputs.
- Measure inference latency, peak memory, and stability over repeated windows.
- Compare embedded predictions with desktop TensorFlow Lite results.

## Connectivity and offline operation
- Test local network communication without cloud dependencies.
- Test disconnect/reconnect and malformed-message handling.
- Confirm the core inference path works with internet access disabled.

## Acceptance evidence
For every test, save date, hardware revision, firmware commit, steps, expected result, actual result, and logs. Mark a test as not run until evidence exists.
