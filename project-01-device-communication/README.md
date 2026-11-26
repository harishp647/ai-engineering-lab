# Project 1 — Alienware to Jetson communication

**Milestone:** The original project successfully returned HTTP 200 on the user's devices. This repository reconstructs that working example with clearer documentation and error handling.

## Goal
Send a message from a Windows Python client to a Linux FastAPI server over a trusted local network and receive JSON.

## Study guide
- [Step-by-step setup](docs/step-by-step-guide.md)
- [Architecture](docs/architecture.md)
- [Code explanation](docs/code-explanation.md)
- [Troubleshooting](docs/troubleshooting.md)
- [Revision notes and interview questions](docs/revision-notes.md)

## API contract
| Method | Path | Purpose |
|---|---|---|
| GET | /health | Verify server availability |
| POST | /echo | Send a JSON message and receive a reply |

This is a networking foundation for future AI inference, not an AI model itself.
