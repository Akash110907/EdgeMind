# EdgeMind audio-model development

## Current status

There is no trained model asset in this repository. Firmware `runInference()` is currently an amplitude-threshold placeholder, not ML inference. The scripts in `software/dataset_tools/` prepare and validate WAV metadata only; they do not train a model.

## Dataset layout

Place legally usable, non-sensitive audio recordings in this layout:

```text
data/audio/
  background_noise/
    recording_001.wav
  alarm/
    recording_002.wav
  glass_break/
    recording_003.wav
```

These are illustrative candidate folders, not an approved final label set. Freeze the task and label definitions with the team before collecting or training data. Keep dataset license, source, attribution and collection notes in a provenance document. Do not commit recordings unless their license permits redistribution and the repository owners approve it.

## Initial audio format contract (provisional)

The dataset validator defaults to uncompressed PCM WAV, mono, 16-bit, 16 kHz. Recordings that do not match are reported; the script does not silently resample or rewrite files. Revisit this contract after selecting the model frontend and deployment runtime.

## Create and validate a manifest

From the repository root:

```powershell
python -m software.dataset_tools.build_manifest data/audio --output artifacts/dataset_manifest.csv
python -m software.dataset_tools.validate_dataset data/audio
```

The manifest records relative path, sample rate, channel count, sample width, frame count and duration. Validation checks WAV metadata only; it does not establish label correctness, representativeness, licensing or suitability for training.

## Leakage-resistant split

Do not randomly split adjacent crops from the same original recording across train and test. Keep source recording/session identities grouped. Add a shared group identifier before splitting when multiple clips originate from one source recording.

## Model selection and embedded integration

1. Freeze task, class labels and operational definition for each label.
2. Record dataset provenance and a speaker/session/source-aware split.
3. Establish a reproducible baseline and report per-class precision, recall, F1, confusion matrix and false-trigger rate.
4. Select a model compatible with ESP32-S3 flash/RAM and a maintained inference runtime.
5. Confirm exact input tensor shape, data type, quantization, operators and frontend.
6. Implement matching feature extraction on device. Do not feed raw PCM to a model expecting MFCC or other features.
7. Measure flash, peak RAM, inference latency and performance on held-out recordings on the actual board.

TensorFlow Lite Micro `micro_speech` is a keyword-spotting example, not a general environmental sound classifier. Do not substitute it for a different task without matching its frontend and labels.

## Generated files

Keep model binaries, datasets and generated headers out of Git by default. Add a model asset only with documented provenance, license, evaluation metrics and a reproducible conversion procedure.
