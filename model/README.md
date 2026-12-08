# EdgeMind audio-model development

## Current status

There is no trained model asset in this repository. Firmware `runInference()` is currently an amplitude-threshold placeholder, not ML inference. The scripts in this directory prepare and validate a dataset manifest only; they do not train a model.

## Dataset layout

Place legally usable, non-sensitive audio recordings in this layout:

```text
data/audio/
  background_noise/
    recording_001.wav
  doorbell/
    recording_002.wav
  clap/
    recording_003.wav
```

Use consistent labels chosen for the approved project scope. Keep the original dataset license, source URL, attribution and collection notes in a separate provenance document. Do not commit recordings unless their license permits redistribution and the repository owners have approved it.

## Audio format contract for the first baseline

The manifest validator expects uncompressed PCM WAV, mono, 16-bit, 16 kHz. Recordings that do not match are reported; the script does not silently resample or rewrite files. The final model frontend may impose different requirements, so freeze the contract again after selecting the model/runtime.

## Create and validate a manifest

From the repository root:

```powershell
python model/tools/build_manifest.py --data-dir data/audio --output model/manifest.csv
python model/tools/validate_manifest.py --manifest model/manifest.csv
```

The manifest contains relative path, label, sample rate, channel count, sample width and duration. The validator checks file existence and WAV properties.

## Leakage-resistant split

Do not randomly split adjacent crops from the same original recording across train and test. Keep source recording/session identities grouped. The current manifest builder records each WAV as an independent source; if multiple clips originate from one source recording, add a shared group identifier before splitting.

## Model selection and embedded integration

1. Freeze task, class labels and operational definition for each label.
2. Record dataset provenance and a speaker/session/source-aware split.
3. Establish a simple baseline and report per-class precision, recall, confusion matrix and false-trigger rate.
4. Select a model compatible with ESP32-S3 flash/RAM and a maintained inference runtime.
5. Confirm exact input tensor shape, data type, quantization, operators and frontend.
6. Implement the matching feature extraction on device. Do not feed raw PCM to a model expecting MFCC or other features.
7. Measure flash, peak RAM, inference latency and performance on held-out recordings on the actual board.

The TensorFlow Lite Micro `micro_speech` example is a keyword-spotting example, not a general environmental sound classifier. Do not substitute it for a different task without matching its frontend and labels.

## Generated files

Keep model binaries, datasets and generated headers out of Git by default. Add a model asset only with documented provenance, license, evaluation metrics and a reproducible conversion procedure.
