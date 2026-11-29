# Code explanation
AgentState is a TypedDict, like a Java DTO carrying workflow fields. StateGraph defines nodes and edges, like a workflow engine. START enters router; conditional edges select a named tool; every tool ends at END.
The router asks Qwen for a single label, not executable code. parse_route validates exact membership in a fixed allowlist. A wrong or malformed label stops execution rather than guessing.
build_agent captures configured IP and optional document/image in a closure. execute calls the selected REST endpoint or reuses Project 6 retrieval functions. No new inference model is installed on Jetson.
The dashboard shows the execution trace, structured results, image or RAG evidence. Unit tests mock the LLM and HTTP calls; hardware tests are separate.
