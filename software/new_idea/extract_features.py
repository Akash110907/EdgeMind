
import librosa
import numpy as np
import soundfile as sf
from pathlib import Path

DATASET_PATH = Path("dataset/raw")
OUTPUT_PATH = Path("dataset/processed")

SAMPLE_RATE = 16000
N_MFCC = 13
DURATION = 2.0

print("EdgeMind MFCC Feature Extraction")

for class_folder in DATASET_PATH.iterdir():

    if not class_folder.is_dir():
        continue

    output_folder = OUTPUT_PATH / class_folder.name
    output_folder.mkdir(parents=True, exist_ok=True)

    for audio_file in class_folder.glob("*.wav"):

        audio, sr = sf.read(audio_file, dtype="float32")

        if audio.ndim > 1:
            audio = audio.mean(axis=1)

        if sr != SAMPLE_RATE:
            audio = librosa.resample(
                audio,
                orig_sr=sr,
                target_sr=SAMPLE_RATE
            )

        target_length = int(SAMPLE_RATE * DURATION)
        audio = librosa.util.fix_length(
            audio,
            size=target_length
        )

        mfcc = librosa.feature.mfcc(
            y=audio,
            sr=SAMPLE_RATE,
            n_mfcc=N_MFCC
        )

        output_file = output_folder / (
            audio_file.stem + ".npy"
        )

        np.save(output_file, mfcc.astype(np.float32))

        print("Processed:", audio_file.name,
              "Shape:", mfcc.shape)

print("\nMFCC extraction completed!")
