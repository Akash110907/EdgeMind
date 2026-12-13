from pathlib import Path

import numpy as np

DATASET_DIR = Path("dataset")
FEATURES_PATH = DATASET_DIR / "X.npy"
LABELS_PATH = DATASET_DIR / "y.npy"

CLASS_NAMES = {
    0: "start",
    1: "stop",
    2: "help",
    3: "background_noise",
}

print("EdgeMind Four-Class Dataset Verification")

if not FEATURES_PATH.is_file():
    raise FileNotFoundError(f"Feature file not found: {FEATURES_PATH}")

if not LABELS_PATH.is_file():
    raise FileNotFoundError(f"Label file not found: {LABELS_PATH}")

X = np.load(FEATURES_PATH)
y = np.load(LABELS_PATH)

print("Features:", X.shape)
print("Labels:", y.shape)
print("Feature dtype:", X.dtype)
print("Label dtype:", y.dtype)

if X.ndim != 3 or X.shape[1:] != (13, 63):
    raise ValueError(
        f"Expected feature shape (samples, 13, 63), received {X.shape}"
    )

if y.ndim != 1 or len(X) != len(y):
    raise ValueError(
        f"Feature/label count mismatch: {len(X)} features, {len(y)} labels"
    )

if not np.issubdtype(y.dtype, np.integer):
    raise TypeError(f"Labels must be integers, received {y.dtype}")

unknown_labels = sorted(set(np.unique(y).tolist()) - set(CLASS_NAMES))
if unknown_labels:
    raise ValueError(f"Unknown class labels found: {unknown_labels}")

if not np.all(np.isfinite(X)):
    raise ValueError("Features contain NaN or infinite values")

print("\nClass distribution:")
for label, name in CLASS_NAMES.items():
    count = int(np.sum(y == label))
    print(f"{name} ({label}): {count}")

missing_classes = [
    name for label, name in CLASS_NAMES.items()
    if not np.any(y == label)
]

if missing_classes:
    raise ValueError(
        "Dataset is missing samples for: " + ", ".join(missing_classes)
    )

print("\nPASS: Four-class dataset structure is valid.")
