# ESP32-S3 firmware location

The maintained starter sketch currently lives at firmware/EdgeMind_ESP32S3/EdgeMind_ESP32S3.ino. It is kept there to avoid duplicating or silently diverging firmware sources.

The sketch captures I2S audio and sends a result to a configured receiver. Its current inference function is an amplitude-threshold placeholder, not TinyML. After a real model is trained and its input contract is fixed, integrate the runtime in the canonical sketch and generate model_data.h from the reviewed model export. Do not create an empty or fabricated model header.
