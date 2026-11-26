# Architecture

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
