# Architecture
```mermaid
sequenceDiagram
    participant A as Alienware Streamlit 8503
    participant F as Jetson FastAPI 8002
    participant L as llama.cpp 8080
    participant G as Orin GPU
    A->>F: POST /generate JSON prompt
    F->>L: Chat completion request
    L->>G: Tokenize and execute model layers
    G-->>L: Next-token scores
    L-->>F: Generated text and token usage
    F-->>A: JSON answer
```
llama.cpp handles tokenization, model execution and sampling; tokenization itself normally runs on CPU. CUDA offloads model layers. The FastAPI gateway validates inputs and handles errors. No persistent history or RAG yet. LAN API has no authentication; do not expose publicly.
