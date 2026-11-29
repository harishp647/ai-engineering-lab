# Architecture
```mermaid
flowchart TD
  PDF[PDF on Alienware] --> P[Extract page text]
  P --> C[Overlapping chunks]
  C --> E[CPU embedding model]
  E --> V[In-memory NumPy vector index]
  Q[User question] --> QE[Same embedding model]
  QE --> R[Cosine similarity retrieval]
  V --> R
  R --> A[Bounded evidence prompt]
  A --> F[Jetson FastAPI 8002]
  F --> L[llama.cpp 8080]
  L --> M[Qwen GGUF]
  M --> D[Answer and evidence in Streamlit]
```
PDF and index stay on Alienware; selected excerpts and question cross the LAN. No persistent vector database yet: NumPy is a minimal exact-search vector index. Normalized vectors make dot product equal cosine similarity. The gateway limits prompts to 2000 characters; the model context is 2048 tokens, a separate constraint.
