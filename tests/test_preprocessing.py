import tempfile
import unittest
import wave
from pathlib import Path

from software.preprocessing.audio_processing import frame_signal, load_mono_pcm16
from software.preprocessing.feature_extraction import extract_frame_features


class AudioProcessingTests(unittest.TestCase):
    def _write_wav(self, path: Path, samples=(0, 1000, -1000, 0), rate=16000, channels=1):
        import struct
        with wave.open(str(path), "wb") as wav_file:
            wav_file.setnchannels(channels)
            wav_file.setsampwidth(2)
            wav_file.setframerate(rate)
            wav_file.writeframes(struct.pack("<" + "h" * len(samples), *samples))

    def test_load_mono_pcm16(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sample.wav"
            self._write_wav(path)
            rate, samples = load_mono_pcm16(path)
            self.assertEqual(rate, 16000)
            self.assertEqual(len(samples), 4)
            self.assertAlmostEqual(samples[1], 1000 / 32768)

    def test_reject_wrong_rate(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sample.wav"
            self._write_wav(path, rate=8000)
            with self.assertRaises(ValueError):
                load_mono_pcm16(path)

    def test_frame_signal(self):
        self.assertEqual(frame_signal([0, 1, 2, 3, 4], 3, 2), [[0, 1, 2], [2, 3, 4]])

    def test_basic_features(self):
        result = extract_frame_features([-1.0, 1.0, -1.0])
        self.assertGreater(result["rms"], 0)
        self.assertEqual(result["zero_crossing_rate"], 1.0)


if __name__ == "__main__":
    unittest.main()
