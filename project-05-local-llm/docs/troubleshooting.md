# Troubleshooting

- CUDA compiler missing: check /usr/local/cuda/bin/nvcc and JetPack packages; do not install desktop drivers.
- Build OOM: stop YOLO, close IDE/browser on Jetson, use -j1.
- Model download fails: check disk, internet and official Hugging Face repository; do not use partial file.
- Model server fails: inspect logs and check port 8080; reduce context to 1024 if necessary.
- No GPU offload: verify CUDA build and startup log; CPU fallback is only diagnostic.
- 503: start llama-server first and wait for model loading.
- 502: inspect model server logs; prompt may exceed context.
- 504: shorten output or prompt and inspect performance.
- Connection refused: verify IP, port 8002 and gateway.
- Slow or poor answers: small quantized model has limited capability; use short prompts. No web access or retrieval built in.
- Project 4 dependency conflicts: do not install torch in Project 5; llama.cpp is independent.
