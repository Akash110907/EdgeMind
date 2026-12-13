from pathlib import Path

import numpy as np

DATASET_PATH = Path("dataset/processed")
OUTPUT_PATH = Path("dataset")

LABELS = {
    "start": 0,
    "stop": 1,
    "help": 2,
    "background_noise": 3,
}

EXPECTED_FEATURE_SHAPE = (13, 63)


def main() -> None:
    features_list = []
    labels_list = []
    class_counts = {}

    print("Preparing EdgeMind four-class dataset...")

    for class_name, label in LABELS.items():
        folder = DATASET_PATH / class_name

        if not folder.is_dir():
            raise FileNotFoundError(
                f"Processed class folder is missing: {folder}"
            )

        files = sorted(folder.glob("*.npy"))
        if not files:
            raise ValueError(
                f"No processed MFCC files found for class: {class_name}"
            )

        count_before = len(features_list)

        for file_path in files:
            features = np.load(file_path)

            if features.shape != EXPECTED_FEATURE_SHAPE:
                raise ValueError(
                    f"Invalid MFCC shape in {file_path}: {features.shape}; "
                    f"expected {EXPECTED_FEATURE_SHAPE}"
                )

            if not np.all(np.isfinite(features)):
                raise ValueError(
                    f"MFCC file contains NaN or infinite values: {file_path}"
                )

            features_list.append(
                np.asarray(features, dtype=np.float32)
            )
            labels_list.append(label)

        class_counts[class_name] = len(features_list) - count_before

    # Validate everything before writing either output file.
    X = np.stack(features_list).astype(np.float32, copy=False)
    y = np.asarray(labels_list, dtype=np.int64)

    if X.ndim != 3 or X.shape[1:] != EXPECTED_FEATURE_SHAPE:
        raise ValueError(f"Unexpected final feature array shape: {X.shape}")

    if len(X) != len(y) or len(X) == 0:
        raise ValueError("Feature and label arrays are empty or mismatched")

    OUTPUT_PATH.mkdir(parents=True, exist_ok=True)

    np.save(OUTPUT_PATH / "X.npy", X)
    np.save(OUTPUT_PATH / "y.npy", y)

    print("\nDataset prepared successfully!")
    print("X shape:", X.shape)
    print("y shape:", y.shape)
    print("X dtype:", X.dtype)
    print("y dtype:", y.dtype)

    print("\nClass distribution:")
    for class_name, count in class_counts.items():
        print(f"{class_name} ({LABELS[class_name]}): {count}")


if __name__ == "__main__":
    main()
