/*
  EdgeMind ESP32-S3 Arduino entry point.

  The maintained firmware source remains in the legacy canonical location.
  This forwarding include keeps the requested software/firmware folder layout
  without creating a second copy that could drift out of sync.

  Compile/verify this entry point with the ESP32 Arduino toolchain before
  hardware use. Credentials remain in the canonical sketch's local secrets.h.
*/
#include "../../../firmware/EdgeMind_ESP32S3/EdgeMind_ESP32S3.ino"
