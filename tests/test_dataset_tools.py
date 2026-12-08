"""Unit tests for hardware-independent WAV dataset utilities."""
import tempfile
import unittest
import wave
from pathlib import Path

from software.dataset_tools.build_manifest import build_manifest
from software.dataset_tools.validate_dataset import validate_dataset


def make_wav(path: Path, rate=16000, channels=1, width=2, frames=1600):
    path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(path), "wb") as audio:
        audio.setnchannels(channels)
        audio.setsampwidth(width)
        audio.setframerate(rate)
        audio.writeframes(b"\x00" * frames * channels * width)


class DatasetToolsTests(unittest.TestCase):
    def test_manifest_records_metadata_and_duration(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "audio"
            make_wav(root / "class_a" / "sample.wav", frames=8000)
            output = Path(temp) / "manifest.csv"
            count = build_manifest(root, output)
            self.assertEqual(count, 1)
            text = output.read_text(encoding="utf-8")
            self.assertIn("class_a/sample.wav", text)
            self.assertIn("0.5", text)

    def test_validator_accepts_expected_format(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            make_wav(root / "valid.wav")
            self.assertEqual(validate_dataset(root), [])

    def test_validator_reports_wrong_sample_rate(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            make_wav(root / "wrong_rate.wav", rate=22050)
            errors = validate_dataset(root)
            self.assertEqual(len(errors), 1)
            self.assertIn("expected rate/channels/sample-width", errors[0])

    def test_validator_reports_empty_dataset(self):
        with tempfile.TemporaryDirectory() as temp:
            self.assertIn("No WAV files found.", validate_dataset(Path(temp)))

    def test_validator_reports_missing_directory(self):
        with tempfile.TemporaryDirectory() as temp:
            missing = Path(temp) / "missing"
            self.assertTrue(validate_dataset(missing))


if __name__ == "__main__":
    unittest.main()
