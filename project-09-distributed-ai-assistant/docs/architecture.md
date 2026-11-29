# Architecture
```mermaid
flowchart LR
 UI[Streamlit] --> G[LangGraph]
 G --> R[Local PDF retrieval]
 G <-->|MCP stdio| M[FastMCP subprocess]
 M -->|REST| A[Monitoring 8000]
 M -->|REST| B[YOLO 8001]
 M -->|REST| C[LLM 8002]
 C --> D[llama.cpp 8080]
```
Routing also calls generate_text via MCP. PDF embeddings remain on Alienware. Evidence is passed to the LLM as a bounded prompt. Tool allowlist and discovered names are checked. No shell tools. History is display-only, not model memory.
