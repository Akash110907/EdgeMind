# Audio preprocessing

audio_processing.py loads uncompressed mono PCM16 WAV files at a specified sample rate and splits sample arrays into complete frames. feature_extraction.py computes basic RMS and zero-crossing-rate descriptors.

These are starter utilities, not MFCC or log-mel features and not a validated model input pipeline. The final preprocessing must match the selected model's training contract and be reproduced on the ESP32-S3.
