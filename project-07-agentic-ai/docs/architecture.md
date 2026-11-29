# Architecture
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
