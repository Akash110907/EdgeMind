"""Dependency-free WAV loading and framing utilities for EdgeMind.

Accepts uncompressed mono 16-bit PCM WAV at the requested rate. It does not
resample, denoise, or implement a model-specific frontend.
"""
from __future__ import annotations

import struct
import wave
from pathlib import Path
from typing import Iterable


def load_mono_pcm16(path: str | Path, expected_sample_rate: int = 16000) -> tuple[int, list[float]]:
    """Load mono PCM16 WAV and return (sample_rate, normalized_float_samples)."""
    if expected_sample_rate <= 0:
        raise ValueError("expected_sample_rate must be positive")
    try:
        with wave.open(str(path), "rb") as wav_file:
            if wav_file.getcomptype() != "NONE":
                raise ValueError("Only uncompressed PCM WAV is supported")
            if wav_file.getnchannels() != 1:
                raise ValueError("Expected mono audio")
            if wav_file.getsampwidth() != 2:
                raise ValueError("Expected 16-bit PCM audio")
            sample_rate = wav_file.getframerate()
            if sample_rate != expected_sample_rate:
                raise ValueError(f"Expected {expected_sample_rate} Hz audio, got {sample_rate} Hz")
            raw = wav_file.readframes(wav_file.getnframes())
    except (wave.Error, EOFError, OSError) as exc:
        raise ValueError(f"Unable to read valid WAV file: {exc}") from exc
    if not raw:
        raise ValueError("WAV file contains no audio samples")
    count = len(raw) // 2
    pcm = struct.unpack("<" + "h" * count, raw[:count * 2])
    return sample_rate, [sample / 32768.0 for sample in pcm]


def frame_signal(samples: Iterable[float], frame_length: int, hop_length: int) -> list[list[float]]:
    """Split samples into complete frames."""
    values = list(samples)
    if frame_length <= 0 or hop_length <= 0:
        raise ValueError("frame_length and hop_length must be positive")
    if len(values) < frame_length:
        return []
    return [values[start:start + frame_length] for start in range(0, len(values) - frame_length + 1, hop_length)]
