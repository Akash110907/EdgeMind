"""Build a CSV inventory of WAV recordings in class-named folders."""
import argparse
import csv
import wave
from pathlib import Path

FIELDS = ["path", "label", "sample_rate", "channels", "sample_width_bytes", "duration_seconds"]


def inspect_wav(path: Path, root: Path) -> dict:
    with wave.open(str(path), "rb") as audio:
        return {
            "path": path.relative_to(root).as_posix(),
            "label": path.parent.name,
            "sample_rate": audio.getframerate(),
            "channels": audio.getnchannels(),
            "sample_width_bytes": audio.getsampwidth(),
            "duration_seconds": round(audio.getnframes() / audio.getframerate(), 6),
        }


def build_manifest(data_dir: Path, output: Path) -> int:
    rows = []
    for path in sorted(data_dir.glob("*/*.wav")):
        try:
            rows.append(inspect_wav(path, data_dir))
        except (wave.Error, EOFError, OSError) as exc:
            print(f"SKIP {path}: {exc}")
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} recording(s) to {output}")
    return len(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=Path("data/audio"))
    parser.add_argument("--output", type=Path, default=Path("model/manifest.csv"))
    args = parser.parse_args()
    if not args.data_dir.is_dir():
        parser.error(f"Dataset directory does not exist: {args.data_dir}")
    build_manifest(args.data_dir, args.output)


if __name__ == "__main__":
    main()
