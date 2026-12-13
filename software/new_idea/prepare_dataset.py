
import numpy as np
from pathlib import Path

DATASET_PATH = Path("dataset/processed")
OUTPUT_PATH = Path("dataset")

LABELS = {
    "start": 0,
    "stop": 1,
    "help": 2,
    "background_noise": 3
}

X = []
y = []

print("Preparing EdgeMind dataset...")

for class_name, label in LABELS.items():
    folder = DATASET_PATH / class_name

    files = sorted(folder.glob("*.npy"))

    for file in files:
        features = np.load(file)

        if features.shape != (13, 63):
            print("Skipping invalid:", file)
            continue

        X.append(features)
        y.append(label)

X = np.asarray(X, dtype=np.float32)
y = np.asarray(y, dtype=np.int64)

OUTPUT_PATH.mkdir(exist_ok=True)

np.save(OUTPUT_PATH / "X.npy", X)
np.save(OUTPUT_PATH / "y.npy", y)

print("\nDataset prepared!")
print("X shape:", X.shape)
print("y shape:", y.shape)

for name, label in LABELS.items():
    print(name, ":", np.sum(y == label))
