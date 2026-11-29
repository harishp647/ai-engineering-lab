# Jetson
Reuse Project 2 (8000), Project 4 (8001), Project 5 (8002 and loopback 8080). No new dependencies. See setup guide. Jetson has shared 8 GB memory: test monitor/general/RAG first; only start YOLO alongside LLM if available memory permits. If insufficient, stop YOLO and defer automatic vision integration; manual vision override works without the LLM router if YOLO is running.
