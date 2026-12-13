import numpy as np

X = np.load("dataset/X.npy")
y = np.load("dataset/y.npy")

print("EdgeMind Dataset Verification")
print("Features:", X.shape)
print("Labels:", y.shape)
print("Data type:", X.dtype)

print("\nClass distribution:")
for label, name in enumerate(["start", "stop", "help"]):
    print(name, ":", np.sum(y == label))

print("\nDataset verification completed!")