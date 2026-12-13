import librosa
import numpy as np
import soundfile as sf
from pathlib import Path

DATASET_PATH = Path("dataset/raw")
OUTPUT_PATH = Path("dataset/processed")

SAMPLE_RATE = 16000
N_MFCC = 13
DURATION = 2.0
TARGET_LENGTH = int(SAMPLE_RATE * DURATION)

# Keep these parameters identical to python_mfcc_reference.py and the
# ESP32-S3 MFCC implementation.
MFCC_PARAMS = {
    "n_mfcc": N_MFCC,
    "n_fft": 2048,
    "hop_length": 512,
    "win_length": 2048,
    "window": "hann",
    "center": True,
    "pad_mode": "constant",
    "n_mels": 128,
    "fmin": 0.0,
    "fmax": SAMPLE_RATE / 2,
    "htk": False,
    "norm": "ortho",
    "lifter": 0,
    "power": 2.0,
    "mel_norm": "slaney",
}


def load_mono_audio(audio_file: Path) -> np.ndarray:
    """Load a WAV file as finite, 16 kHz, mono float32 audio."""
    audio, sample_rate = sf.read(audio_file, dtype="float32")

    if audio.ndim > 1:
        audio = audio.mean(axis=1, dtype=np.float32)

    if sample_rate != SAMPLE_RATE:
        audio = librosa.resample(
            audio,
            orig_sr=sample_rate,
            target_sr=SAMPLE_RATE,
        )

    audio = librosa.util.fix_length(audio, size=TARGET_LENGTH)
    audio = np.asarray(audio, dtype=np.float32)

    if not np.all(np.isfinite(audio)):
        raise ValueError(f"Non-finite audio samples found in {audio_file}")

    return audio


def main() -> None:
    if not DATASET_PATH.is_dir():
        raise FileNotFoundError(f"Raw dataset folder not found: {DATASET_PATH}")

    processed_count = 0

    print("EdgeMind MFCC Feature Extraction")

    for class_folder in sorted(DATASET_PATH.iterdir()):
        if not class_folder.is_dir():
            continue

        audio_files = sorted(class_folder.glob("*.wav"))
        if not audio_files:
            print(f"No WAV files found for class: {class_folder.name}")
            continue

        output_folder = OUTPUT_PATH / class_folder.name
        output_folder.mkdir(parents=True, exist_ok=True)

        for audio_file in audio_files:
            audio = load_mono_audio(audio_file)

            mfcc = librosa.feature.mfcc(
                y=audio,
                sr=SAMPLE_RATE,
                **MFCC_PARAMS,
            ).astype(np.float32)

            if mfcc.shape != (N_MFCC, 63):
                raise ValueError(
                    f"Unexpected MFCC shape {mfcc.shape} for {audio_file}; "
                    "expected (13, 63)"
                )

            output_file = output_folder / f"{audio_file.stem}.npy"
            np.save(output_file, mfcc)
            processed_count += 1

            print(f"Processed: {audio_file} | Shape: {mfcc.shape}")

    print(f"\nMFCC extraction completed! Files processed: {processed_count}")


if __name__ == "__main__":
    main()
