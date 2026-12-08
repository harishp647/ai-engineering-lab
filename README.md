# ai-engineering-lab
Hands-on AI engineering projects using Python, NVIDIA Jetson, FastAPI, LLMs, RAG and Agentic AI.

## Unified architecture and revision guide

[**ARCHITECTURE.md — All nine projects**](ARCHITECTURE.md): master and individual Mermaid diagrams, execution flows, Java analogies, reported test results, service startup, troubleshooting and conference revision notes. The guide records the latest validation status; the original project table below retains its earlier status descriptions.

## AI-assisted development and model attribution

This repository is a hands-on learning project developed and tested by its maintainer with **AI-assisted code references, explanations, debugging guidance, and documentation**. **ChatGPT (OpenAI)** and **Claude (Anthropic)** are acknowledged as AI assistants referenced during the learning and development process. AI-generated suggestions are not a substitute for review and verification; features and test results are documented separately.

| Category | Tool or model | Role / attribution |
|---|---|---|
| Coding and documentation assistance | **ChatGPT — GPT-6** | Current ChatGPT assistant model used for assistance, documentation, and repository updates on December 8, 2026. This does **not** establish that GPT-6 was used for every earlier code change. |
| Other AI assistance referenced | **Claude (Anthropic) — exact model version not confirmed** | Acknowledged as a referenced assistant; the particular Claude model/version and its contribution to individual files have not been verified from development records. |
| AI inference in Projects 5–9 | **Qwen2.5-1.5B-Instruct (Q4_K_M GGUF)** | Locally deployed language model running through llama.cpp on Jetson; *not* the assistant that authored the repository. |
| AI vision inference in Projects 4, 7 and 9 | **YOLO11n** | Object-detection model running through PyTorch on Jetson. |
| RAG embeddings in Projects 6, 7 and 9 | **sentence-transformers/all-MiniLM-L6-v2** | Local text embedding model used for retrieval on Alienware. |

**Attribution scope:** Exact historical ChatGPT/Claude versions, prompts, generated-code percentages and file-by-file authorship are not established by the repository. The GPT-6 entry documents the model in this current ChatGPT interaction, not a retrospective claim about every project. Verify and amend the Claude version if a saved session or model selector identifies it.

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
