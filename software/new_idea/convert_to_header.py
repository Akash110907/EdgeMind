
from pathlib import Path

model_path = Path("models/edgemind_model_int8.tflite")
header_path = Path("models/edgemind_model.h")

if not model_path.exists():
    raise FileNotFoundError(f"Model not found: {model_path}")

model_data = model_path.read_bytes()

with header_path.open("w") as f:
    f.write("#pragma once\n")
    f.write("#include <cstddef>\n\n")
    f.write("alignas(16) const unsigned char edgemind_model[] = {\n")

    for i in range(0, len(model_data), 12):
        chunk = model_data[i:i + 12]
        line = ", ".join(f"0x{byte:02x}" for byte in chunk)
        f.write("    " + line + ",\n")

    f.write("};\n\n")
    f.write(
        f"const unsigned int edgemind_model_len = "
        f"{len(model_data)};\n"
    )

print("C header generated successfully!")
print("Output:", header_path)
print("Model bytes:", len(model_data))
