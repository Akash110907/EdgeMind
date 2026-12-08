# EdgeMind Software Design

- software/chatbot/: Streamlit demonstration, deterministic response engine, HTTP helper and Flask receiver.
- software/ai_model/: dataset, training and trained-model workspace.
- software/preprocessing/: dependency-free WAV loading, framing and basic signal descriptors.
- software/firmware/: target layout documentation; canonical sketch remains in firmware/EdgeMind_ESP32S3/.
- software/dataset_tools/: WAV metadata manifest and format validation.
- tests/: automated Python tests.

The existing firmware sends result JSON to a laptop receiver. The separate Python client helper describes a future device-hosted /infer route; current firmware does not implement it. Basic RMS/ZCR descriptors are exploratory only. A final model must define its exact input tensor, preprocessing, quantization and output labels.
