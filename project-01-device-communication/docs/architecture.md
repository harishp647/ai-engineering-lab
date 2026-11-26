# Architecture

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
