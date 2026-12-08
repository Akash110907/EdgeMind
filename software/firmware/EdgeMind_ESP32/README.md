# ESP32-S3 firmware entry point

The requested sketch entry point is `EdgeMind_ESP32.ino`. It forwards to the
maintained source at `firmware/EdgeMind_ESP32S3/EdgeMind_ESP32S3.ino`, avoiding
two divergent copies. Verify the forwarding include with the ESP32 Arduino
toolchain before using it for a hardware build.

The current inference function is an amplitude-threshold placeholder, not
TinyML. After a real model is trained and its input contract is fixed, integrate
the runtime in the canonical sketch and generate `model_data.h` from the
reviewed model export. Do not create an empty or fabricated model header.
