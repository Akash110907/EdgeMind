"""Basic signal descriptors, not the final TinyML model frontend."""
from __future__ import annotations

import math
from collections.abc import Sequence


def extract_frame_features(frame: Sequence[float]) -> dict[str, float]:
    """Return RMS amplitude and zero-crossing rate for one frame."""
    if not frame:
        raise ValueError("frame must not be empty")
    values = [float(sample) for sample in frame]
    if not all(math.isfinite(sample) for sample in values):
        raise ValueError("frame samples must be finite numbers")
    rms = math.sqrt(sum(sample * sample for sample in values) / len(values))
    crossings = sum(1 for left, right in zip(values, values[1:]) if (left < 0 <= right) or (right < 0 <= left))
    return {"rms": rms, "zero_crossing_rate": crossings / max(1, len(values) - 1)}


def extract_features(frames: Sequence[Sequence[float]]) -> list[dict[str, float]]:
    """Extract basic descriptors from each frame."""
    return [extract_frame_features(frame) for frame in frames]
