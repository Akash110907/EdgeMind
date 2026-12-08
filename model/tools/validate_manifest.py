"""Validate the WAV metadata recorded in a dataset manifest."""
import argparse
import csv
import wave
from pathlib import Path

EXPECTED_RATE = 16000
EXPECTED_CHANNELS = 1
EXPECTED_WIDTH = 2


def validate_manifest(manifest: Path, data_root: Path) -> list[str]:
    problems = []
    with manifest.open(newline="", encoding="utf-8") as handle:
        for line, row in enumerate(csv.DictReader(handle), start=2):
            path = data_root / row["path"]
            if not path.is_file():
                problems.append(f"line {line}: missing file {path}")
                continue
            try:
                with wave.open(str(path), "rb") as audio:
                    actual = (audio.getframerate(), audio.getnchannels(), audio.getsampwidth())
                recorded = (int(row["sample_rate"]), int(row["channels"]), int(row["sample_width_bytes"]))
                if actual != recorded:
                    problems.append(f"line {line}: manifest metadata differs from file for {path}")
                if actual != (EXPECTED_RATE, EXPECTED_CHANNELS, EXPECTED_WIDTH):
                    problems.append(
                        f"line {line}: expected PCM WAV {EXPECTED_RATE} Hz, mono, "
                        f"{EXPECTED_WIDTH * 8}-bit; got {actual}"
                    )
            except (wave.Error, EOFError, OSError, ValueError, KeyError) as exc:
                problems.append(f"line {line}: cannot validate {path}: {exc}")
    return problems


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, default=Path("model/manifest.csv"))
    parser.add_argument("--data-dir", type=Path, default=Path("data/audio"))
    args = parser.parse_args()
    if not args.manifest.is_file():
        parser.error(f"Manifest does not exist: {args.manifest}")
    problems = validate_manifest(args.manifest, args.data_dir)
    if problems:
        for problem in problems:
            print(f"ERROR: {problem}")
        raise SystemExit(1)
    print("Manifest valid: all files are PCM WAV, 16 kHz, mono, 16-bit.")


if __name__ == "__main__":
    main()
