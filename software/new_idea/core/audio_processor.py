
from pathlib import Path

import librosa
import numpy as np

# EdgeMind audio configuration
SAMPLE_RATE = 16000
AUDIO_DURATION = 1.0
N_MFCC = 13

SAMPLES_PER_AUDIO = int(SAMPLE_RATE * AUDIO_DURATION)


def load_audio(file_path):
    """Load an audio file as 16 kHz mono audio."""
    path = Path(file_path)

    if not path.is_file():
        raise FileNotFoundError(f"Audio file not found: {path}")

    audio, _ = librosa.load(
        path,
        sr=SAMPLE_RATE,
        mono=True,
        duration=AUDIO_DURATION
    )

    return prepare_audio(audio)


def prepare_audio(audio):
    """Convert audio into a fixed one-second array."""
    audio = np.asarray(audio, dtype=np.float32).flatten()

    if not np.all(np.isfinite(audio)):
        raise ValueError("Audio contains invalid values.")

    if len(audio) < SAMPLES_PER_AUDIO:
        audio = np.pad(
            audio,
            (0, SAMPLES_PER_AUDIO - len(audio))
        )
    else:
        audio = audio[:SAMPLES_PER_AUDIO]

    return audio


def extract_mfcc(audio):
    """Extract 13 MFCC features from prepared audio."""
    audio = prepare_audio(audio)

    features = librosa.feature.mfcc(
        y=audio,
        sr=SAMPLE_RATE,
        n_mfcc=N_MFCC
    )

    return features.T.astype(np.float32)
