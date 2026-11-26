# Revision notes

## Five-minute recap
Project 1 sent text using POST /echo. Project 2 retrieves hardware data using GET /system-info. Server runs on Jetson; client runs on Alienware. Swagger reflects the running server, not local client code.

## Dry run
Alienware sends GET → Uvicorn receives → FastAPI invokes system_info → psutil measures CPU/RAM/disk → subprocess collects tegrastats → regex extracts metrics → dictionary becomes JSON → requests parses it → terminal prints values.

Example (illustrative): CPU 12.5%, logical CPUs 6, RAM 35%, GPU 0%, CPU 43°C. Zero GPU means reported idle; null means unavailable.

## Interview questions
1. Why GET instead of POST? Reading metrics does not require a request body or change application state.
2. Why psutil and tegrastats? psutil supplies general system metrics; tegrastats supplies Jetson-specific metrics.
3. Why timeout? tegrastats is continuous; bound the collection time and clean up the process.
4. Why data.items()? Iterate all dictionary entries without hardcoding output keys.
5. Why None rather than zero? Missing measurement is not evidence of idle hardware.
6. Why 0.0.0.0? Listen on all local IPv4 interfaces so Alienware can connect; use Jetson's actual IP in the client.
7. Why not modify client.py from Project 1? Each client can call its own endpoint; server defines routes.
8. What is next? Streamlit dashboard, then AI inference and resource monitoring.

## Verification checklist
- [ ] Install dependencies on both devices
- [ ] Run standalone hardware test on Jetson
- [ ] Inspect tegrastats output
- [ ] Start Project 2 server and verify /health and /system-info
- [ ] Verify /echo and /studentData still work
- [ ] Run monitor.py from Alienware
- [ ] Run live_monitor.py and stop with Ctrl+C
- [ ] Compare metrics against Jetson tools

Hardware testing is pending. Dependencies are unpinned for initial learning; record tested versions after validation.
