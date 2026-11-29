# Project 07 — Agentic AI
A bounded LangGraph routing agent on Alienware selects one read-only tool using the existing Jetson Qwen LLM. Tools: hardware monitoring, PDF RAG, YOLO detection, general LLM. No new Jetson server or paid API. Dashboard port 8505.

Status: implementation ready; tests and hardware validation pending.
This is a single-tool routing agent, not an autonomous multi-step planner or native function-calling implementation. Model output is validated against an allowlist; invalid output stops execution. Optional manual override helps debug routing.

See [setup](docs/step-by-step-guide.md), [architecture](docs/architecture.md), [code explanation](docs/code-explanation.md), [troubleshooting](docs/troubleshooting.md), [revision notes](docs/revision-notes.md).
