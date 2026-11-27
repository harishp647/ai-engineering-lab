# Architecture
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
