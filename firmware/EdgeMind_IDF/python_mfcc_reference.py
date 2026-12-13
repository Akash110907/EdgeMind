import numpy as np
import librosa

# Match the ESP32-S3 test configuration
SAMPLE_RATE = 16000
SAMPLES = 32000
FREQUENCY = 440.0
AMPLITUDE = 0.5

# Generate the same 440 Hz sine wave using float32
i = np.arange(SAMPLES, dtype=np.float32)
time = i / np.float32(SAMPLE_RATE)

audio = (
    np.float32(AMPLITUDE)
    * np.sin(
        np.float32(2.0 * np.pi)
        * np.float32(FREQUENCY)
        * time
    )
).astype(np.float32)

# Calculate MFCC using explicit Librosa parameters
mfcc = librosa.feature.mfcc(
    y=audio,
    sr=SAMPLE_RATE,
    n_mfcc=13,
    n_fft=2048,
    hop_length=512,
    win_length=2048,
    window="hann",
    center=True,
    pad_mode="constant",
    n_mels=128,
    fmin=0.0,
    fmax=8000.0,
    htk=False,
    norm="ortho",
    lifter=0,
    power=2.0,
    mel_norm="slaney"
)

print("Librosa version:", librosa.__version__)
print("Audio shape:", audio.shape)
print("MFCC shape:", mfcc.shape)

print("\nFirst 5 coefficients, first 5 frames:")
for coefficient in range(5):
    print(
        f"MFCC[{coefficient}]:",
        " ".join(f"{mfcc[coefficient, frame]:.6f}" for frame in range(5))
    )

np.save("python_mfcc_reference.npy", mfcc)
print("\nSaved: python_mfcc_reference.npy")
