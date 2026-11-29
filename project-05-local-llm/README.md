# Project 5 — Local LLM inference

Run a quantized Qwen2.5 1.5B Instruct model using llama.cpp on Jetson and access it from Alienware. No paid API or cloud inference. Initial model download requires internet. Status: implementation ready; build and hardware testing pending.

[Setup](docs/step-by-step-guide.md) | [Architecture](docs/architecture.md) | [Code explanation](docs/code-explanation.md) | [Troubleshooting](docs/troubleshooting.md) | [Revision notes](docs/revision-notes.md)

Ports: llama.cpp 8080 (Jetson loopback only), FastAPI 8002 (trusted LAN), Streamlit 8503 (Alienware loopback). Stop Project 4 while testing to conserve shared RAM. Project 2/3 monitoring can remain running. Model files are not committed. Review model license before redistribution.
