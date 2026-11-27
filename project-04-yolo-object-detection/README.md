# Project 4 — YOLO Object Detection

Status: implementation ready; JetPack/PyTorch compatibility and hardware testing pending.

Upload a JPEG or PNG from Alienware to Jetson, run pretrained YOLO11n inference, and return labels, confidence, bounding boxes and an annotated image. GPU is the default; CPU fallback is explicit. Project 2 stays on port 8000; Project 4 uses 8001. Project 3 can monitor hardware during inference.

- [Setup](docs/step-by-step-guide.md)
- [Architecture](docs/architecture.md)
- [Code explanation](docs/code-explanation.md)
- [Troubleshooting](docs/troubleshooting.md)
- [Revision notes](docs/revision-notes.md)

Use trusted LAN only. Model weights download on first startup if absent. Ultralytics software/model licensing (AGPL-3.0 or enterprise terms) should be reviewed before commercial deployment. No model weights or images are committed.
