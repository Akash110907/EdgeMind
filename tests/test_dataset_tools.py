import csv
import sys
import tempfile
import unittest
import wave
from pathlib import Path

TOOLS_DIR = Path(__file__).resolve().parents[1] / "model" / "tools"
sys.path.insert(0, str(TOOLS_DIR))

from build_manifest import build_manifest
from validate_manifest import validate_manifest


def write_wav(path: Path, rate=16000, channels=1, width=2, frames=1600):
    path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(path), "wb") as audio:
        audio.setnchannels(channels)
        audio.setsampwidth(width)
        audio.setframerate(rate)
        audio.writeframes(b"\x00" * frames * channels * width)


class DatasetManifestTests(unittest.TestCase):
    def test_manifest_records_valid_wav_metadata(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "audio"
            output = Path(tmp) / "manifest.csv"
            write_wav(root / "doorbell" / "sample.wav")
            self.assertEqual(build_manifest(root, output), 1)
            with output.open(newline="", encoding="utf-8") as handle:
                row = next(csv.DictReader(handle))
            self.assertEqual(row["label"], "doorbell")
            self.assertEqual(row["sample_rate"], "16000")
            self.assertEqual(row["channels"], "1")
            self.assertEqual(row["sample_width_bytes"], "2")
            self.assertEqual(validate_manifest(output, root), [])

    def test_validator_rejects_wrong_sample_rate(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "audio"
            output = Path(tmp) / "manifest.csv"
            write_wav(root / "clap" / "sample.wav", rate=8000)
            build_manifest(root, output)
            problems = validate_manifest(output, root)
            self.assertTrue(any("expected PCM WAV" in p for p in problems))

    def test_validator_detects_missing_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "audio"
            output = Path(tmp) / "manifest.csv"
            root.mkdir()
            output.write_text(
                "path,label,sample_rate,channels,sample_width_bytes,duration_seconds\n"
                "doorbell/missing.wav,doorbell,16000,1,2,1.0\n",
                encoding="utf-8",
            )
            problems = validate_manifest(output, root)
            self.assertTrue(any("missing file" in p for p in problems))


if __name__ == "__main__":
    unittest.main()
