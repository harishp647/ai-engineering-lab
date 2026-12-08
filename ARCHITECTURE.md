# AI Engineering Lab — Unified Architecture & Revision Guide

One common reference for all nine projects. Updated 2026-11-29. Architecture is based on the individual project documentation; validation status is based on reported experiments, not a new test run.

## Contents
- [AI-assisted development and model attribution](#ai-assisted-development-and-model-attribution)
- [Master architecture](#master-architecture)
- [Project 1 — Device Communication](#project-1)
- [Project 2 — Remote Jetson Monitoring](#project-2)
- [Project 3 — Streamlit Monitoring Dashboard](#project-3)
- [Project 4 — YOLO Object Detection](#project-4)
- [Project 5 — Local LLM Inference](#project-5)
- [Project 6 — Retrieval-Augmented Generation (RAG)](#project-6)
- [Project 7 — Agentic AI with LangGraph](#project-7)
- [Project 8 — Model Context Protocol (MCP)](#project-8)
- [Project 9 — Distributed AI Assistant](#project-9)
- [Service ports and startup](#service-ports-and-startup)
- [Revision and conference reference](#revision-and-conference-reference)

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

## Master architecture

```mermaid
flowchart TD
 subgraph A["Alienware X14 — 32 GB RAM, RTX 3060 6 GB"]
 UI["P9 Streamlit 8506"] --> G["P9 LangGraph workflow (P7 concepts)"]
 G --> R["P6 PDF retrieval and embeddings"]
 R --> G
 G <-->|MCP stdio| M["P9 FastMCP (extends P8)"]
 D["P3 Monitoring dashboard 8501"]
 end
 subgraph J["Jetson Orin Nano — 8 GB shared memory"]
 S["P2 FastAPI 8000"] --> H["psutil / tegrastats"]
 V["P4 FastAPI 8001"] --> Y["YOLO11n / PyTorch"]
 F["P5 FastAPI 8002"] --> L["llama.cpp 8080"]
 L --> Q["Qwen GGUF"]
 Y --> GPU["CUDA GPU / shared RAM"]
 Q --> GPU
 end
 M -->|P1 REST LAN| S
 M -->|REST| V
 M -->|REST| F
 D -->|REST| S
```

Project 1 establishes the network pattern; Projects 2–5 provide services and dashboards; Projects 6–8 introduce retrieval, orchestration and tool integration; Project 9 combines them. P9 has its own graph, not a direct invocation of the P7 graph. MCP client and server run on Alienware. Jetson provides inference and telemetry.

<a id="project-1"></a>

## Project 1 — Device Communication

```mermaid
sequenceDiagram
    participant A as Alienware / client.py
    participant J as Jetson / FastAPI
    A->>J: GET /health
    J-->>A: 200 JSON status
    A->>J: POST /echo with JSON message
    J->>J: Validate message with Pydantic
    J-->>A: 200 JSON reply
```

Alienware initiates the request. Jetson listens on TCP port 8000 through Uvicorn. FastAPI routes requests by method and path. Pydantic validates the POST body. FastAPI serializes the returned dictionary to JSON. The client parses it and prints individual fields. The IP identifies the device; the port identifies the listening service. A future inference endpoint can reuse this architecture.


**Objective:** Establish a reusable client/server foundation over the local network.

**Flow:** Alienware sends GET /health or POST /echo; Uvicorn receives HTTP, FastAPI dispatches by method and path, Pydantic validates the body, and the response dictionary is serialized to JSON. The client calls response.json().

**Key concepts:** IP identifies a host, port identifies a listening service, HTTP method and path identify an operation. GET reads; POST submits data. A 405 means the method is wrong; 404 means the route is absent; connection refused usually means no listener or a rejected connection.

**Java analogy:** FastAPI = Spring Boot REST controller; Pydantic BaseModel = DTO; @app.post = @PostMapping; requests = RestTemplate/WebClient; Uvicorn = web server.

**Code pattern:**
```python
class EchoRequest(BaseModel):
    message: str

@app.post("/echo")
def echo(data: EchoRequest):
    return {"received_message": data.message}
```
Illustrative minimal snippet, not the complete endpoint.

**Verified:** HTTP 200 echo and Swagger testing. Project 2 adds studentData; do not assume it exists in Project 1.

**Explain:** I established REST-based communication between my laptop and Jetson as the foundation for remote inference.

[Project architecture](project-01-device-communication/docs/architecture.md) · [Setup](project-01-device-communication/docs/step-by-step-guide.md) · [Code explanation](project-01-device-communication/docs/code-explanation.md) · [Revision notes](project-01-device-communication/docs/revision-notes.md)

---

<a id="project-2"></a>

## Project 2 — Remote Jetson Monitoring

```mermaid
sequenceDiagram
    participant A as Alienware monitor.py
    participant F as Jetson FastAPI
    participant P as psutil
    participant T as tegrastats
    A->>F: GET /system-info
    F->>P: CPU, RAM, disk
    P-->>F: System metrics
    F->>T: Start subprocess
    T-->>F: GPU and temperatures
    F-->>A: JSON metrics
```

Alienware is the client; Jetson is the server. Metrics are measured on Jetson, not Alienware. FastAPI routes requests to Python functions; Uvicorn listens on TCP port 8000. psutil samples CPU over one second; tegrastats runs for up to 2.5 seconds before cleanup. Each live-monitor iteration waits five seconds after the request completes. There is no database or historical storage. Missing GPU data is null, not zero. Jetson shares system memory with its GPU; RAM metrics are not dedicated VRAM metrics.


**Objective:** Expose Jetson hardware telemetry remotely.

**Flow:** GET /system-info invokes psutil for CPU, RAM and disk, and a tegrastats subprocess for GPU and temperature. Regex extracts GR3D_FREQ and CPU/GPU temperatures. The subprocess is cleaned up after its timeout; missing readings are null. Alienware parses JSON. The live client waits five seconds after each completed request.

**Key concepts:** CPU utilization, GPU utilization, memory pressure, sampling, subprocess, timeout, observability. Jetson uses shared system memory, not separate dedicated VRAM.

**Java analogy:** Spring Boot Actuator plus an OS metrics collector; subprocess resembles ProcessBuilder.

**Historical verified sample (via Project 8):** CPU 2.5%, six cores, RAM 5.43/7.44 GiB (73%), disk 19%, GPU 0%, CPU 51.437 C, GPU 50.718 C. These are not current readings. The direct monitoring client also worked. Live-loop validation is not recorded.

**Troubleshooting:** Use project-02-remote-monitoring/jetson/venv, not the parent venv. Missing uvicorn means the wrong interpreter or missing dependency.

**Explain:** I exposed hardware telemetry to observe resource constraints during edge inference.

[Project architecture](project-02-remote-monitoring/docs/architecture.md) · [Setup](project-02-remote-monitoring/docs/step-by-step-guide.md) · [Code explanation](project-02-remote-monitoring/docs/code-explanation.md) · [Revision notes](project-02-remote-monitoring/docs/revision-notes.md)

---

<a id="project-3"></a>

## Project 3 — Streamlit Monitoring Dashboard

```mermaid
sequenceDiagram
    participant B as Alienware browser
    participant S as Streamlit on Alienware
    participant J as Jetson Project 2 FastAPI
    participant H as psutil and tegrastats
    B->>S: Open dashboard on port 8501
    S->>J: GET /system-info on port 8000
    J->>H: Collect metrics
    H-->>J: Hardware readings
    J-->>S: JSON
    S-->>B: Metric cards and charts
    loop Automatic refresh when enabled
        S->>J: GET /system-info
        J-->>S: New sample
        S-->>B: Updated dashboard
    end
```

Streamlit runs Python on Alienware, not in the browser. The browser displays its UI. Project 2 remains the data provider. Session state stores up to 120 successful samples in Alienware memory; no database or permanent history. Each browser session polls independently. Refresh timing is approximate because API calls take several seconds.


**Objective:** Visualize Project 2 telemetry in a browser.

**Flow:** Streamlit runs Python on Alienware, polls Jetson, stores up to 120 samples in session state, converts them to chart data with pandas, and renders metrics, charts and raw JSON. st.fragment supports periodic refresh (default 10 seconds; 5–60 second slider). RAM warning at 80%. Each browser session polls independently.

**Key concepts:** polling versus push, session state versus persistence, partial reruns, time-series visualization, client/server separation. No database; history is lost with the session.

**Java analogy:** React dashboard consuming Spring Boot REST, except UI logic runs in Python.

**Verified:** Core dashboard functionality demonstrated. Historical RAM reduction to 43.7% after closing memory-heavy applications is not a live reading.

**Explain:** I built an observability dashboard to diagnose memory bottlenecks and visualize hardware utilization.

[Project architecture](project-03-streamlit-dashboard/docs/architecture.md) · [Setup](project-03-streamlit-dashboard/docs/step-by-step-guide.md) · [Code explanation](project-03-streamlit-dashboard/docs/code-explanation.md) · [Revision notes](project-03-streamlit-dashboard/docs/revision-notes.md)

---

<a id="project-4"></a>

## Project 4 — YOLO Object Detection

```mermaid
sequenceDiagram
    participant A as Alienware Streamlit or CLI
    participant J as Jetson FastAPI port 8001
    participant Y as YOLO11n model
    A->>J: POST /detect multipart image
    J->>J: Validate and decode image
    J->>Y: predict image on CUDA
    Y-->>J: Boxes, classes, confidence
    J-->>A: JSON and base64 annotated JPEG
    A->>A: Display image and detections
```
Project 2 (8000) and Project 3 (8501) remain independent. Project 4 UI uses 8502. A single model is loaded at startup and a lock serializes inference to limit concurrent GPU work. No persistent image storage on Jetson. This is a LAN lab, not a hardened public API.


**Objective:** Deploy GPU-powered image object detection.

**Flow:** Upload multipart image to /detect. Validate maximum 10 MiB and 20 megapixels; decode with Pillow to RGB. Load YOLO11n once at startup, check CUDA availability, serialize predictions with a lock. Predict at imgsz=640 and conf=0.25. Return label, confidence, xyxy coordinates, inference_ms and base64 annotated JPEG. Display results on Alienware.

**Key concepts:** YOLO = You Only Look Once; object detection identifies and locates objects; confidence is a model score, not a guarantee; bounding boxes describe pixel coordinates; CUDA enables GPU computing; base64 encodes bytes as text. No training performed.

**Java analogy:** MultipartFile upload to a singleton inference service with concurrency control.

**Verified through Project 7:** dog 93.86%, cat 87.31%, couch 52.36%, potted plant 42.7%; model inference 27.78 ms, full agent latency 8.48 s. These measure different scopes.

**Troubleshooting:** Use existing Jetson .venv, verify torch.cuda.is_available(), start port 8001; do not casually reinstall Jetson PyTorch. Stop YOLO when testing LLM if shared RAM is constrained.

**Explain:** I deployed YOLO11n as a remote CUDA inference service returning structured detections and annotated images.

[Project architecture](project-04-yolo-object-detection/docs/architecture.md) · [Setup](project-04-yolo-object-detection/docs/step-by-step-guide.md) · [Code explanation](project-04-yolo-object-detection/docs/code-explanation.md) · [Revision notes](project-04-yolo-object-detection/docs/revision-notes.md)

---

<a id="project-5"></a>

## Project 5 — Local LLM Inference

```mermaid
sequenceDiagram
    participant A as Alienware Streamlit 8503
    participant F as Jetson FastAPI 8002
    participant L as llama.cpp 8080
    participant G as Orin GPU
    A->>F: POST /generate JSON prompt
    F->>L: Chat completion request
    L->>G: Execute offloaded model layers
    G-->>L: Next-token scores
    L-->>F: Generated text and token usage
    F-->>A: JSON answer
```
llama.cpp handles tokenization, model execution and sampling; tokenization itself normally runs on CPU. CUDA offloads model layers. The FastAPI gateway validates inputs and handles errors. No persistent history or RAG yet. LAN API has no authentication; do not expose publicly.


**Objective:** Serve a local language model without a paid inference API.

**Flow:** Alienware POST /generate sends a prompt. FastAPI validates 1–2000 characters, max_tokens 1–256 (default 128), temperature 0–1 (default 0.3). It calls llama.cpp /v1/chat/completions on loopback 8080. llama.cpp tokenizes on CPU, executes model layers (CUDA offload requested), samples next tokens and repeats until stop or length limit. Gateway returns answer, usage and finish_reason.

**Model:** Qwen2.5-1.5B-Instruct Q4_K_M GGUF, actual file 1.1 GB. Context configured at 2048 tokens. Quantization reduces weight precision; theoretical 1.5B raw weights: FP32 6 GB, FP16 3 GB, INT8 1.5 GB, 4-bit 0.75 GB. Actual file and runtime memory differ due to metadata, mixed precision, KV cache and buffers.

**Key concepts:** parameters, tokenization, autoregressive generation, temperature, context window, quantization, GGUF, inference vs training. Character limit is not a token limit.

**Java analogy:** FastAPI gateway is a REST facade; llama.cpp is a separate model runtime.

**Verified:** /health and generation worked; earlier 3.42 s end-to-end, 73 prompt and 128 completion tokens, length limit reached. GPU layer offload verification remains pending; check startup logs and tegrastats during generation.

**Explain:** I deployed a quantized local LLM on Jetson and exposed it through a lightweight API gateway.

[Project architecture](project-05-local-llm/docs/architecture.md) · [Setup](project-05-local-llm/docs/step-by-step-guide.md) · [Code explanation](project-05-local-llm/docs/code-explanation.md) · [Revision notes](project-05-local-llm/docs/revision-notes.md)

---

<a id="project-6"></a>

## Project 6 — Retrieval-Augmented Generation (RAG)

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


**Objective:** Ground answers in a user-provided document without retraining.

**Indexing:** pypdf extracts page text, normalizes whitespace, splits into 450-character chunks with 75-character overlap and retains page metadata. CPU all-MiniLM-L6-v2 produces normalized 384-dimensional embeddings. NumPy stores vectors in memory. One text PDF, up to 10 MiB, 100 pages, 2000 chunks; no OCR.

**Query:** Embed question using the same encoder; calculate scores = vectors @ query; normalized dot product equals cosine similarity. Sort descending, retrieve top 1–3 (default 3), construct evidence prompt within 2000 characters, send to Project 5. The PDF and index stay on Alienware; excerpts cross LAN. Question max 400 characters. Prompt asks for page citations and abstention when evidence is insufficient.

**Key concepts:** embeddings represent meaning numerically; cosine similarity compares vector directions, not factual confidence; chunk overlap preserves boundary context; RAG adds context at inference, whereas fine-tuning updates model weights. NumPy is an exact-search index, not a persistent vector database.

**Java analogy:** Search service retrieves relevant records, then builds a bounded request to a generation service.

**Verified:** 9 chunks indexed from Spring Boot notes; DI answer generated in 1.43 s (309 prompt, 36 completion tokens). Citation omitted. Atlas port 9123 on page 3 is an expected factual test, not a verified result.

**Explain:** I implemented semantic retrieval with local embeddings and evidence-grounded generation on Jetson.

[Project architecture](project-06-rag/docs/architecture.md) · [Setup](project-06-rag/docs/step-by-step-guide.md) · [Code explanation](project-06-rag/docs/code-explanation.md) · [Revision notes](project-06-rag/docs/revision-notes.md)

---

<a id="project-7"></a>

## Project 7 — Agentic AI with LangGraph

```mermaid
flowchart TD
 Q[Question on Alienware] --> R[LangGraph router]
 R --> L[Jetson LLM chooses tool label]
 L --> V{Validate allowlist}
 V -->|monitor| M[Project 2 GET system-info]
 V -->|rag| P[Project 6 retrieve and Project 5 generate]
 V -->|vision| Y[Project 4 POST detect]
 V -->|general| G[Project 5 POST generate]
 V -->|invalid| E[Stop with error]
 M --> A[Display result and trace]
 P --> A
 Y --> A
 G --> A
```
One routing call and one tool execution maximum. Manual override bypasses routing LLM. Monitoring and vision return structured data directly, not a second LLM synthesis. No shell execution, arbitrary tool URLs, write actions, or autonomous loops. Trusted LAN only; no authentication.


**Objective:** Select a tool based on user intent using a stateful graph.

**Flow:** StateGraph starts at router, which asks local Qwen for one label (monitor, rag, vision, general), validates against an allowlist, then follows a conditional edge to one execution node and END. Manual override bypasses classification. Monitoring and vision return structured results directly; RAG retrieves evidence and generates; general calls generation. Invalid routing stops with an error.

**Key concepts:** state, node, edge, conditional edge, routing, tool, trace, guardrail. This is a single-tool routing agent, not autonomous multi-step planning, native function calling or persistent memory.

**Java analogy:** State machine plus Strategy pattern; route enum selects a service implementation.

**Verified:** Automatic vision routing, four detections, 8.48 s end-to-end; other three routes not independently verified in Project 7.

**Explain:** I used LangGraph to select and execute specialized tools, with route validation and manual override.

[Project architecture](project-07-agentic-ai/docs/architecture.md) · [Setup](project-07-agentic-ai/docs/step-by-step-guide.md) · [Code explanation](project-07-agentic-ai/docs/code-explanation.md) · [Revision notes](project-07-agentic-ai/docs/revision-notes.md)

---

<a id="project-8"></a>

## Project 8 — Model Context Protocol (MCP)

```mermaid
flowchart LR
 A[CLI host] --> B[MCP client]
 B <-->|stdio JSON-RPC| C[FastMCP server on Alienware]
 C -->|HTTP LAN| D[Jetson monitoring 8000]
 C -->|HTTP LAN| E[Jetson LLM 8002]
```
Client launches server subprocess, initializes session, lists tools and optionally calls one. Server wraps fixed REST endpoints. stdout is reserved for protocol messages. No public listener or authentication; use trusted LAN.


**Objective:** Standardize AI tool discovery and invocation.

**Flow:** Alienware CLI launches FastMCP server.py as a subprocess using the same Python interpreter. ClientSession initializes, lists tools and schemas, calls selected tool, then reads result. MCP uses JSON-RPC over stdio, not a network listener. Server wraps fixed Jetson REST endpoints.

| Tool | REST endpoint | Arguments |
|---|---|---|
| get_system_info | GET 8000/system-info | none |
| get_llm_health | GET 8002/health | none |
| generate_text | POST 8002/generate | prompt |

**Key concepts:** host, client, server, transport, schema, discovery, invocation. MCP complements REST; it does not replace it. stdout is reserved for protocol messages. The CLI selects tools manually; no model routing in this project.

**Java analogy:** Integration adapter or service facade with discoverable contracts.

**Verified:** All three tools invoked successfully. structuredContent was null; JSON was in content[0].text. The model incorrectly expanded MCP as Master Control Panel in one test; protocol success does not guarantee factual correctness. Unit tests not confirmed.

**Explain:** I built an MCP client and server that discover and invoke existing REST services through standardized tool definitions.

[Project architecture](project-08-mcp/docs/architecture.md) · [Setup](project-08-mcp/docs/step-by-step-guide.md) · [Code explanation](project-08-mcp/docs/code-explanation.md) · [Revision notes](project-08-mcp/docs/revision-notes.md)

---

<a id="project-9"></a>

## Project 9 — Distributed AI Assistant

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


**Objective:** Integrate the lab into one distributed conversational application.

**Flow:** Streamlit starts an MCP subprocess per request, initializes session and discovers tools. LangGraph router uses manual override or generate_text via MCP to classify one of five routes. Execute node maps route to a discovered, allowlisted tool. RAG retrieves local PDF evidence and sends a bounded prompt; vision sends base64 image to MCP, which decodes it and sends multipart to Jetson. Results include answer, details, evidence, annotated image, latency and trace. Recent chat history is display-only, not model memory.

| Route | Tool | Backend |
|---|---|---|
| monitor | get_system_info | 8000/system-info |
| health | get_llm_health | 8002/health |
| general | generate_text | 8002/generate |
| rag | generate_text | local retrieval + 8002/generate |
| vision | detect_objects | 8001/detect |

**Verified manual RAG:** Question: What is this doc about? Answer summarized Spring Boot annotations, services, reliability and fictional Atlas. 9 indexed chunks; pages 2, 3, 1 retrieved with similarities 0.223, 0.205, 0.187. 5.31 s end-to-end; 302 prompt + 104 completion = 406 tokens; 20 cached prompt tokens; finish_reason stop. Four MCP tools discovered; trace router: rag, MCP tools/call: generate_text. Missing explicit citations; broad question had low similarity scores.

**Debugging:** Initial WinError 10061 was unavailable port 8002; restored gateway. Next auto route failed because Qwen echoed prompt text instead of a valid label. parse_route correctly rejected it; async TaskGroup wrapped the exception. Manual rag bypassed classifier and succeeded.

**Proposed (not implemented):** Hybrid routing: deterministic high-confidence intent rules, LLM classification for ambiguous questions, strict validation, fallback/clarification, structured error trace. Evaluate ambiguous requests and prompt injection. Do not silently select an unrelated tool.

**Pending:** Automatic routing reliability, integrated vision/monitor/health/general tests, citation accuracy, factual/abstention evaluation and unit test confirmation.

**Explain:** I separated orchestration and retrieval on Alienware from inference on Jetson, using LangGraph and MCP to integrate services. Manual document QA succeeded in 5.31 seconds. I am improving agent reliability and evaluation.

[Project architecture](project-09-distributed-ai-assistant/docs/architecture.md) · [Setup](project-09-distributed-ai-assistant/docs/step-by-step-guide.md) · [Code explanation](project-09-distributed-ai-assistant/docs/code-explanation.md) · [Revision notes](project-09-distributed-ai-assistant/docs/revision-notes.md)

---

## Service ports and startup

| Device | Port | Service |
|---|---:|---|
| Jetson | 8000 | P1/P2 communication and monitoring (use P2 for capstone) |
| Jetson | 8001 | P4 YOLO |
| Jetson | 8002 | P5 FastAPI gateway |
| Jetson loopback | 8080 | llama.cpp |
| Alienware loopback | 8501 | P3 dashboard |
| Alienware loopback | 8502 | P4 dashboard |
| Alienware loopback | 8503 | P5 dashboard |
| Alienware loopback | 8504 | P6 dashboard |
| Alienware loopback | 8505 | P7 dashboard |
| Alienware loopback | 8506 | P9 dashboard |

MCP stdio requires no network port. Example Jetson LAN IP: 192.168.1.170 (verify hostname -I).

### Jetson startup (separate terminals, existing environments)

```bash
cd ~/ai-lab/GitHublab/ai-engineering-lab/project-05-local-llm/jetson/llama.cpp
curl http://127.0.0.1:8080/health
# Only if not running:
./build/bin/llama-server -m models/qwen2.5-1.5b-instruct-q4_k_m.gguf --alias local-qwen --host 127.0.0.1 --port 8080 -ngl 99 -c 2048 -np 1
```
```bash
cd ~/ai-lab/GitHublab/ai-engineering-lab/project-05-local-llm/jetson
source .venv/bin/activate
python -m uvicorn main:app --host 0.0.0.0 --port 8002
```
```bash
cd ~/ai-lab/GitHublab/ai-engineering-lab/project-02-remote-monitoring/jetson
source venv/bin/activate
python -m uvicorn main:app --host 0.0.0.0 --port 8000
```
```bash
cd ~/ai-lab/GitHublab/ai-engineering-lab/project-04-yolo-object-detection/jetson
source .venv/bin/activate
python -m uvicorn main:app --host 0.0.0.0 --port 8001
```
Only start YOLO if needed and memory permits. Keep terminals running; check free -h and tegrastats. Avoid running duplicate servers.

### Alienware capstone

```powershell
cd D:\0.AIProjects\GitHubData\ai-engineering-lab
git pull --ff-only origin main
cd project-09-distributed-ai-assistant\alienware
curl.exe http://192.168.1.170:8002/health
.\.venv\Scripts\python.exe -m streamlit run dashboard.py --server.address 127.0.0.1 --server.port 8506
```

Upload PDF, index, select manual rag, ask a question. Test Atlas port (expected 9123, page 3), unrelated question (expected abstention), then other routes. Auto classification remains unreliable. Use manual vision if LLM is stopped.

## Revision and conference reference

| Concept | Meaning |
|---|---|
| AI / ML / deep learning | Intelligent tasks / learned patterns / multilayer neural networks |
| Generative AI / LLM | Content generation / language model |
| Training vs inference | Update weights vs use trained weights |
| Quantization | Reduce weight precision |
| Embedding | Numerical representation of meaning |
| Semantic search | Retrieve by meaning |
| RAG | Retrieve evidence before generation |
| Context engineering | Select and organize model inputs |
| LangGraph | Workflow state and orchestration |
| MCP | Standard tool/context integration protocol |
| Guardrail | Validation or constraint around behavior |
| Hallucination | Unsupported or incorrect generated content |
| Evaluation | Measure correctness, reliability and performance |
| Observability | Metrics, logs and traces |
| LLMOps | Operate and maintain LLM applications |
| Edge AI | Inference near the device or data source |
| Multimodal | Multiple data types; this lab uses separate vision and text models |

### Revision questions and answers

- **RAG vs LLM?** Retrieval supplies evidence; LLM generates language.
- **LangGraph vs MCP?** Orchestration vs standardized tool discovery and invocation.
- **FastAPI vs llama.cpp?** API gateway vs inference runtime.
- **Why Jetson?** Local edge inference and resource-constrained deployment.
- **Why embeddings?** Semantic retrieval.
- **Why quantization?** Lower weight memory requirements.
- **Why did auto routing fail?** The model returned prompt text, not a valid route.
- **How improve reliability?** Hybrid routing, constrained outputs, validation, fallback and evaluation.
- **Does capstone remember conversations?** No; displayed history is not model context.
- **Production readiness?** Trusted LAN prototype; add authentication, TLS, authorization, rate limits, resource scheduling, persistent storage where needed, prompt-injection defenses and systematic evaluation.

### Questions for AI engineers

Ask about structured outputs and invalid tool selection; MCP authorization; RAG retrieval and groundedness metrics; context budgets; small-model instruction following; shared-memory inference optimization; agent evaluation; latency and error observability; enterprise scaling.

### One-minute introduction

I am a Java Full Stack Developer with Spring Boot, microservices, AWS and distributed systems experience, transitioning into AI engineering. I built nine hands-on projects using Alienware and Jetson, progressing from REST communication and monitoring to computer vision, local LLMs, RAG, LangGraph and MCP. My distributed assistant demonstrated manual end-to-end document QA in 5.31 seconds. I am now exploring reliable routing, context engineering, evaluation and production-grade AI architecture.

### Validation checklist

- [x] Core device communication, monitoring, dashboard, vision, LLM and RAG demonstrated
- [x] P7 automatic vision route demonstrated
- [x] P8 three tools invoked
- [x] P9 manual RAG and four-tool discovery demonstrated
- [ ] Verify GPU offload logs
- [ ] P9 hybrid routing implementation and automatic route tests
- [ ] P9 integrated health, general, monitor and vision tests
- [ ] Citation, factual accuracy and abstention evaluation
- [ ] Confirm unit test execution

This guide records reported results, not new hardware tests. All services are trusted-LAN prototypes. No code changes or hybrid routing implementation are included in this documentation update.
