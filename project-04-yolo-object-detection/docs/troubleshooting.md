# Troubleshooting

- CUDA unavailable: inspect JetPack version, torch build and check_cuda.py; do not assume CUDA toolkit alone enables PyTorch GPU.
- torchvision NMS error: install matching Jetson torch/torchvision builds.
- pip wants to replace torch: stop; resolve compatible dependency constraints.
- Model download fails: obtain official weights on a trusted internet connection and set YOLO_MODEL to local path.
- Out of memory: close PyCharm/Chromium on Jetson, check free -h, use nano model, avoid concurrent inference; CPU mode is diagnostic only.
- Connection refused: confirm port 8001, correct IP and server logs.
- 413: use a smaller image. 400: use a valid JPEG/PNG.
- No boxes: try a clear image of a supported COCO class.
- GPU chart shows zero: inference may be shorter than sampling interval; inspect CUDA health and tegrastats.
- First inference slow: model initialization and warmup can add latency.
