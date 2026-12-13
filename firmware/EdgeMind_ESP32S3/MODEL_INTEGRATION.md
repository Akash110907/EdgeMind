\# EdgeMind – Model Integration Record



\## 1. Model

\- File: edgemind\_4class\_v2.tflite

\- Format: TensorFlow Lite

\- Model size: 27,660 bytes

\- Data type: Float32

\- Architecture: CNN

\- Parameters: 5,988



\## 2. Input Tensor

\- Shape: \[1, 13, 63, 1]

\- Data type: float32

\- Quantization: None



\## 3. Output Tensor

\- Shape: \[1, 4]

\- Data type: float32

\- Output: Class probabilities



\## 4. Class Mapping

\- 0: start

\- 1: stop

\- 2: help

\- 3: background\_noise



\## 5. Audio Processing

\- Sample rate: 16,000 Hz

\- Channels: Mono

\- Duration: 2 seconds

\- Samples: 32,000

\- MFCC coefficients: 13

\- FFT size: 2,048

\- Hop length: 512

\- Window: Hann

\- DCT type: 2

\- DCT normalization: Ortho

\- Mel normalization: Slaney

\- Power: 2.0

\- Librosa version: 1.0.1



\## 6. Model Validation

\- Validation accuracy: 87.5%

\- Validation samples: 40

\- Dataset samples: 200

\- TFLite validation: 87.5%



Note: Preliminary validation on a small dataset. Not a measure of real-world performance.



\## 7. Model Integrity

\- Original model: 27,660 bytes

\- C++ header: 27,660 model bytes

\- SHA-256:

&#x20; 4148D2F8C0AD0EBD7204F6AB95EA5F9370243E055385C1F304C69422C8B1CFE8

\- Exact match: True



\## 8. Firmware Integration Status

\- Model training: Complete

\- TFLite conversion: Complete

\- C++ header generation: Complete

\- Header integrity verification: Complete

\- ESP32-S3 inference: Pending

\- ESP32 MFCC implementation: Pending

\- Hardware testing: Pending
