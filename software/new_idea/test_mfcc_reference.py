
import numpy as np
import librosa
from pathlib import Path

SAMPLE_RATE = 16000
N_MFCC = 13
DURATION = 2.0

# Existing reference feature
reference_path = Path("edgemind_reference_mfcc.npy")

# Original audio used for this reference
audio_path = Path("dataset/raw/background_noise/background_noise_001.wav")

reference = np.load(reference_path)

audio, sr = librosa.load(
    audio_path,
    sr=SAMPLE_RATE,
    mono=True
)

audio = librosa.util.fix_length(
    audio,
    size=int(SAMPLE_RATE * DURATION)
)

mfcc = librosa.feature.mfcc(
    y=audio,
    sr=SAMPLE_RATE,
    n_mfcc=N_MFCC
).astype(np.float32)

print("Reference shape:", reference.shape)
print("New shape:", mfcc.shape)

if reference.shape != mfcc.shape:
    print("FAIL: Shape mismatch")
else:
    difference = np.abs(reference - mfcc)

    print("Maximum difference:", difference.max())
    print("Mean difference:", difference.mean())

    if np.allclose(reference, mfcc, rtol=1e-5, atol=1e-5):
        print("PASS: MFCC reference reproduced")
    else:
        print("CHECK: MFCC values differ")
