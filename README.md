# EdgeMind — ESP32-S3 On-Chip Edge AI Processing

Vishvakarma Awards 2026–27 · Application ID: **VK26-IITI-AHM-0463**

**Team:** Akash S · Pranov Bhalaji AV · SenthilKumaran J

## Project status

EdgeMind is being developed as an ESP32-S3 audio-event processing prototype. The current firmware captures I2S audio, applies an amplitude-threshold placeholder and sends a status result to a configured HTTP receiver.

**The current firmware is not performing machine-learning inference.** There is no trained audio classifier, TensorFlow Lite model, TensorFlow Lite Micro runtime, physical hardware validation or measured model accuracy in this repository yet. The laptop Streamlit interface is a deterministic rule-based demonstration, not a generative AI assistant.

## Repository structure

```text
EdgeMind/
├── software/
│   ├── chatbot/
│   │   ├── app.py
│   │   ├── app_backup.py
│   │   ├── chatbot_engine.py
│   │   ├── esp32_client.py
│   │   ├── esp32_receiver.py
│   │   └── requirements.txt
│   ├── ai_model/
│   │   ├── dataset/
│   │   ├── training/
│   │   └── trained_model/
│   ├── preprocessing/
│   │   ├── audio_processing.py
│   │   └── feature_extraction.py
│   ├── dataset_tools/
│   └── firmware/
│       └── EdgeMind_ESP32/
│           ├── EdgeMind_ESP32.ino
│           ├── README.md
│           └── model_data.h.example
├── firmware/
│   └── EdgeMind_ESP32S3/
│       └── EdgeMind_ESP32S3.ino   # maintained source included by the entry point
├── documentation/
│   ├── architecture.md
│   ├── software_design.md
│   └── testing.md
├── docs/                           # detailed project planning and test docs
├── tests/
└── README.md
```

The requested `model.tflite` and generated `model_data.h` are intentionally absent until a real model is trained, evaluated, licensed and converted. The requested Arduino sketch path is a forwarding entry point to the maintained source under `firmware/EdgeMind_ESP32S3/`, so there is no second divergent firmware copy. Verify the forwarding include with the ESP32 Arduino toolchain before hardware use.

## Run the laptop demo (Windows PowerShell)

```powershell
python -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
python -m pip install -r software/chatbot/requirements.txt
streamlit run software/chatbot/app.py
```

Run the test suite:

```powershell
python -m unittest discover -s tests -v
```

## Dataset metadata tools

```powershell
python -m software.dataset_tools.build_manifest data/audio --output artifacts/dataset_manifest.csv
python -m software.dataset_tools.validate_dataset data/audio
```

These utilities inspect WAV metadata only. The new preprocessing helpers load mono PCM16 WAV and compute basic RMS/zero-crossing descriptors. Those descriptors are exploratory and are **not** the final model frontend or MFCC pipeline.

## Development rules

1. Freeze the audio-event task and class labels with the team.
2. Record dataset source, license, provenance and source-aware train/validation/test split.
3. Define the exact model sample rate, windowing, feature tensor, quantization and output labels.
4. Train and evaluate a compact model before exporting it.
5. Reproduce the exact frontend on the ESP32-S3 and integrate a compatible TinyML runtime.
6. Measure latency, RAM, flash use and held-out performance on the actual board.
7. Mark a feature complete only after its test passes; hardware claims require physical testing.

See [architecture](documentation/architecture.md), [software design](documentation/software_design.md), [testing](documentation/testing.md), [development roadmap](docs/development-roadmap.md), and [model guidance](model/README.md).

## Security and data handling

- Keep credentials in ignored local files; never commit passwords or tokens.
- Do not publish recordings without redistribution rights and appropriate consent.
- The current HTTP receiver is intended only for a trusted local network.
- Review `SECURITY.md` and `CONTRIBUTING.md` before contributing.
