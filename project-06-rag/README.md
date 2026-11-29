# Project 06 — Retrieval-Augmented Generation (RAG)

Upload a text-based PDF on Alienware, embed its chunks locally, retrieve relevant passages and ask the existing Jetson Project 5 gateway to answer with source references.

Status: implementation ready; end-to-end hardware testing pending.

- Alienware: Python 3.11, Streamlit, pypdf, sentence-transformers, NumPy in-memory vector index.
- Jetson: reuse Project 5 FastAPI (8002) and llama.cpp (8080).
- Dashboard: localhost:8504. No paid API. Initial embedding model download requires internet.
- English text PDFs only; no OCR, persistent index or conversation memory.
- Keep services on trusted LAN; PDF excerpts travel to Jetson over HTTP.

See [setup](docs/step-by-step-guide.md), [architecture](docs/architecture.md), [code explanation](docs/code-explanation.md), [troubleshooting](docs/troubleshooting.md), [revision notes](docs/revision-notes.md).
