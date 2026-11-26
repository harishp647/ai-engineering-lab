# Architecture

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
