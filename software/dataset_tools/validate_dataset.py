"""Validate WAV metadata consistency; does not resample or alter recordings."""
from __future__ import annotations

import argparse
import wave
from pathlib import Path


def validate_dataset(dataset_dir: Path, sample_rate: int = 16000, channels: int = 1,
                     sample_width_bytes: int = 2) -> list[str]:
    root = dataset_dir.resolve()
    if not root.is_dir():
        return [f"Dataset directory does not exist: {root}"]
    files = sorted(p for p in root.rglob("*") if p.is_file() and p.suffix.lower() == ".wav")
    errors: list[str] = []
    if not files:
        return ["No WAV files found."]
    for path in files:
        try:
            with wave.open(str(path), "rb") as audio:
                actual = (audio.getframerate(), audio.getnchannels(), audio.getsampwidth())
            expected = (sample_rate, channels, sample_width_bytes)
            if actual != expected:
                errors.append(f"{path.relative_to(root)}: expected rate/channels/sample-width "
                              f"{expected}, got {actual}")
        except (wave.Error, OSError) as exc:
            errors.append(f"{path.relative_to(root)}: unreadable WAV ({exc})")
    return errors


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dataset_dir", type=Path)
    parser.add_argument("--sample-rate", type=int, default=16000)
    parser.add_argument("--channels", type=int, default=1)
    parser.add_argument("--sample-width-bytes", type=int, default=2)
    args = parser.parse_args()
    errors = validate_dataset(args.dataset_dir, args.sample_rate, args.channels, args.sample_width_bytes)
    if errors:
        print("Dataset validation failed:")
        for error in errors:
            print(f"- {error}")
        raise SystemExit(1)
    print("Dataset metadata validation passed.")


if __name__ == "__main__":
    main()
