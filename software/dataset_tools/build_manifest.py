"""Create a CSV inventory of WAV files without modifying audio.

Usage:
    python -m software.dataset_tools.build_manifest DATASET_DIR --output manifest.csv
"""
from __future__ import annotations

import argparse
import csv
import wave
from pathlib import Path

FIELDS = ("relative_path", "sample_rate_hz", "channels", "sample_width_bytes", "frames", "duration_seconds")


def inspect_wav(path: Path, root: Path) -> dict[str, object]:
    with wave.open(str(path), "rb") as audio:
        frames = audio.getnframes()
        rate = audio.getframerate()
        return {
            "relative_path": path.relative_to(root).as_posix(),
            "sample_rate_hz": rate,
            "channels": audio.getnchannels(),
            "sample_width_bytes": audio.getsampwidth(),
            "frames": frames,
            "duration_seconds": round(frames / rate, 6) if rate else 0,
        }


def build_manifest(dataset_dir: Path, output: Path) -> int:
    root = dataset_dir.resolve()
    if not root.is_dir():
        raise NotADirectoryError(f"Dataset directory does not exist: {root}")
    files = sorted(p for p in root.rglob("*") if p.is_file() and p.suffix.lower() == ".wav")
    output.parent.mkdir(parents=True, exist_ok=True)
    rows = []
    failures = []
    for path in files:
        try:
            rows.append(inspect_wav(path, root))
        except (wave.Error, OSError) as exc:
            failures.append(f"{path}: {exc}")
    with output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    if failures:
        raise ValueError("Invalid WAV file(s):\n" + "\n".join(failures))
    return len(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dataset_dir", type=Path)
    parser.add_argument("--output", type=Path, default=Path("dataset_manifest.csv"))
    args = parser.parse_args()
    count = build_manifest(args.dataset_dir, args.output)
    print(f"Manifest created: {args.output} ({count} WAV file(s))")


if __name__ == "__main__":
    main()
