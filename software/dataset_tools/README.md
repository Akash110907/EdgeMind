# EdgeMind dataset tools

These standard-library utilities inventory and validate WAV metadata. They do not record, download, resample, normalize, label, train, or run inference.

## Build a CSV manifest

From the repository root:

```powershell
python -m software.dataset_tools.build_manifest path\to\dataset --output artifacts\dataset_manifest.csv
```

## Validate the expected input format

Defaults are mono, 16 kHz, 16-bit PCM:

```powershell
python -m software.dataset_tools.validate_dataset path\to\dataset
```

Override expectations when required:

```powershell
python -m software.dataset_tools.validate_dataset path\to\dataset --sample-rate 22050 --channels 1 --sample-width-bytes 2
```

The tools only inspect WAV headers. A successful metadata check does not establish that recordings are correctly labelled, representative, licensed, or suitable for model training.

## Tests

```powershell
python -m unittest tests.test_dataset_tools -v
```

Keep recordings out of Git unless there is explicit permission, a clear license, and a deliberate decision to publish them. Prefer documenting dataset source, license, consent, and version in metadata.
