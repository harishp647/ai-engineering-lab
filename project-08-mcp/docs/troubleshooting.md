# Troubleshooting
- Connection refused: verify Jetson IP, port and backend service.
- MCP import missing: use Project 8 .venv Python and install requirements.
- Protocol errors: never print debug text to server stdout; use stderr.
- Tool error: inspect isError and returned content; check backend logs.
- Timeout: verify LLM health and memory; client timeout is 220 seconds.
- Do not expose unauthenticated REST services to internet.
