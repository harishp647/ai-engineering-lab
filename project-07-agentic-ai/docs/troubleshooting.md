# Troubleshooting
- Invalid route: small Qwen may return prose instead of a label. Use manual override to isolate tool behavior; record auto routing failures.
- 503/502: check Project 5 llama.cpp and gateway.
- Connection refused: check relevant service ports 8000, 8001, 8002 and Jetson IP.
- Missing PDF/image: upload and index PDF or upload image.
- Memory pressure: stop YOLO and use monitor/general/RAG first. Vision override can work without LLM.
- Import errors: run from alienware folder; keep Project 6 folder in same repo; install requirements in Project 7 environment.
- RAG wrong answer: inspect retrieved passages and page references. No guaranteed grounding.
- Never expose these unauthenticated services publicly. Uploaded excerpts/images cross LAN over HTTP.
