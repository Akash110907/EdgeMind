# EdgeMind Model Development Specification (Draft)

## Initial engineering target

The first embedded demonstrator should be a compact audio event classifier, not an unrestricted conversational assistant. The model receives a fixed-duration mono audio window and returns one label plus a confidence score. A separate application may present the result to the user.

## Candidate labels

The following are candidates for validation with the project team, not a frozen taxonomy:
- `glass_break`
- `alarm`
- `scream`
- `background_noise`
- `unknown`

Do not add safety-critical claims based only on classifier output. The model is an experimental demonstrator and can miss events or produce false alarms.

## Input contract (provisional)

- PCM audio, mono
- 16,000 samples/second
- 16-bit signed samples
- Fixed window length selected after dataset and latency review
- Explicit handling for clipping, silence, and unsupported input

## Output contract (provisional)

```json
{
  "model_version": "0.1.0",
  "label": "background_noise",
  "confidence": 0.0,
  "inference_status": "ok"
}
```

Confidence must be calibrated/evaluated; it must not be described as a probability unless calibration supports that interpretation.

## Required evaluation

Report overall accuracy alongside per-class precision, recall, F1, confusion matrix, and false-positive rate on representative background audio. Split data by speaker/source where possible. Keep a final test set untouched until model selection is complete.

## Deployment gates

1. Establish a reproducible baseline in Python.
2. Verify preprocessing consistency between training and inference.
3. Convert and compare TensorFlow Lite outputs against the source model.
4. Estimate model tensor arena and flash requirements.
5. Only then attempt TensorFlow Lite Micro deployment.
6. Record actual board measurements separately from desktop estimates.

No trained model or ESP32 inference is claimed by this specification.
