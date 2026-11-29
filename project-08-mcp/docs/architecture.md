# Architecture
```mermaid
flowchart LR
 A[CLI host] --> B[MCP client]
 B <-->|stdio JSON-RPC| C[FastMCP server on Alienware]
 C -->|HTTP LAN| D[Jetson monitoring 8000]
 C -->|HTTP LAN| E[Jetson LLM 8002]
```
Client launches server subprocess, initializes session, lists tools and optionally calls one. Server wraps fixed REST endpoints. stdout is reserved for protocol messages. No public listener or authentication; use trusted LAN.
