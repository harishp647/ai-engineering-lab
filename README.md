# ai-engineering-lab
Hands-on AI engineering projects using Python, NVIDIA Jetson, FastAPI, LLMs, RAG and Agentic AI.

## Unified architecture and revision guide

[**ARCHITECTURE.md — All nine projects**](ARCHITECTURE.md): master and individual Mermaid diagrams, execution flows, Java analogies, reported test results, service startup, troubleshooting and conference revision notes. The guide records the latest validation status; the original project table below retains its earlier status descriptions.

## Projects

| Project | Learning focus | Status |
|---|---|---|
| [01 — Device communication](project-01-device-communication/README.md) | Python, FastAPI, REST, local networking | Original lab completed |
| [02 — Remote Jetson monitoring](project-02-remote-monitoring/README.md) | psutil, tegrastats, remote REST monitoring | Implementation ready; hardware testing pending |
| [03 — Streamlit dashboard](project-03-streamlit-dashboard/README.md) | Streamlit, pandas, live charts, REST integration | Implementation ready; hardware and browser testing pending |
| [04 — YOLO object detection](project-04-yolo-object-detection/README.md) | Computer vision, CUDA, model inference, image upload | Implementation ready; hardware testing pending |
| [05 — Local LLM inference](project-05-local-llm/README.md) | Generative AI, GGUF, quantization, llama.cpp, CUDA | Implementation ready; hardware testing pending |
| [06 — Retrieval-Augmented Generation](project-06-rag/README.md) | PDF extraction, embeddings, cosine retrieval, grounded generation | Implementation ready; end-to-end testing pending |
| [07 — Agentic AI](project-07-agentic-ai/README.md) | LangGraph, model-based routing, tool execution | Implementation ready; testing pending |
| [08 — Model Context Protocol](project-08-mcp/README.md) | MCP discovery, schemas, stdio, tool invocation | All three MCP tools verified; unit tests pending |
| [09 — Distributed AI Assistant](project-09-distributed-ai-assistant/README.md) | LangGraph, MCP, RAG, vision, local LLM | Implementation ready; testing pending |

Start with the Project 1 study guide, then review the code explanations and revision notes. Keep virtual environments and credentials out of Git.
