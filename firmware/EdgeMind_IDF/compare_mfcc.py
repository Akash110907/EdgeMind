
import re
import numpy as np

# Load Python reference
python_mfcc = np.load("python_mfcc_reference.npy")

# Load ESP32 output
esp32_rows = {}

with open("esp32_mfcc_output.txt", "r") as file:
    for line in file:
        match = re.match(r"MFCC_ROW_(\d+):\s*(.*)", line.strip())

        if match:
            row = int(match.group(1))
            values = np.array(
                [float(x) for x in match.group(2).split()],
                dtype=np.float32
            )
            esp32_rows[row] = values

# Validate rows
if len(esp32_rows) != 13:
    raise ValueError(f"Expected 13 rows, found {len(esp32_rows)}")

esp32_mfcc = np.vstack([esp32_rows[i] for i in range(13)])

if python_mfcc.shape != esp32_mfcc.shape:
    raise ValueError("Matrix dimensions do not match!")

# Calculate errors
difference = np.abs(python_mfcc - esp32_mfcc)

max_error = np.max(difference)
mean_error = np.mean(difference)
rmse = np.sqrt(np.mean((python_mfcc - esp32_mfcc) ** 2))

# Relative error with denominator safeguard
relative_error = difference / np.maximum(
    np.abs(python_mfcc), 1e-6
)

max_relative_error = np.max(relative_error)

# Correlation
correlation = np.corrcoef(
    python_mfcc.flatten(),
    esp32_mfcc.flatten()
)[0, 1]

worst_index = np.unravel_index(
    np.argmax(difference), difference.shape
)

print("===== MFCC VALIDATION =====")
print("Python shape:", python_mfcc.shape)
print("ESP32 shape:", esp32_mfcc.shape)

print(f"\nMaximum absolute error: {max_error:.8f}")
print(f"Mean absolute error   : {mean_error:.8f}")
print(f"RMSE                  : {rmse:.8f}")
print(f"Maximum relative error: {max_relative_error:.8f}")
print(f"Pearson correlation   : {correlation:.8f}")

print(
    f"\nWorst difference: coefficient {worst_index[0]}, "
    f"frame {worst_index[1]}"
)

print("\n===== ERROR BY COEFFICIENT =====")

for i in range(13):
    print(
        f"MFCC[{i}] mean error: {np.mean(difference[i]):.8f} | "
        f"max error: {np.max(difference[i]):.8f}"
    )

print("\nValidation completed.")
