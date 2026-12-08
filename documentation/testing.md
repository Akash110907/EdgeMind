# EdgeMind Testing

## Python unit tests
Run from the repository root:

```powershell
python -m unittest discover -s tests -v
```

## Preprocessing
The starter helpers accept uncompressed mono 16-bit PCM WAV at the requested sample rate. They reject invalid WAV files, stereo input, unexpected sample rates and unsupported sample widths.

## Hardware tests still required
Verify actual ESP32-S3 board and INMP441 wiring; confirm I2S capture; confirm receiver communication on a trusted LAN; replace the threshold placeholder only after model/frontend selection; measure model latency, RAM, flash and held-out metrics; record repeatable results.

Passing Python tests does not establish physical hardware operation.
