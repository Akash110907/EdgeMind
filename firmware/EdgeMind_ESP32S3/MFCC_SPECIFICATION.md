# EdgeMind MFCC Specification

## Audio Input

* Sample rate: 16000 Hz
* Channels: Mono
* Duration: 2 seconds
* Samples: 32000
* Data type: float32

## Audio Preprocessing

* Convert stereo to mono by averaging channels.
* Resample to 16000 Hz when required.
* Pad or truncate to 32000 samples.

## MFCC Extraction

\- Number of Mel filters: 128

\- Minimum Mel frequency: 0 Hz

\- Maximum Mel frequency: 8000 Hz

\- HTK Mel scale: False

\- Reference level: 1.0

\- Maximum dB clipping: 80.0

\- STFT centering: True

\- STFT padding: Constant

\- Window length: 2048

\- Window: Periodic Hann (Librosa default)Model Input

* Shape: (1, 13, 63, 1)
* Data type: float32

## Classification

0 = start
1 = stop
2 = help
3 = background\_noise

## Important

ESP32 preprocessing must match the Python training
pipeline before model inference.
