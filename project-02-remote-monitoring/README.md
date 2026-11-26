# Project 2 — Remote Jetson Hardware Monitoring

Status: implementation ready; hardware testing pending. This is a learning implementation, not a production monitoring service.

Alienware retrieves CPU utilization, logical CPU count, RAM, root filesystem usage, GPU utilization and CPU/GPU temperatures from Jetson Orin Nano using HTTP JSON.

## Start here
- [Step-by-step setup](docs/step-by-step-guide.md)
- [Architecture](docs/architecture.md)
- [Code explanation](docs/code-explanation.md)
- [Troubleshooting](docs/troubleshooting.md)
- [Revision notes](docs/revision-notes.md)

## Source
- [Jetson API](jetson/main.py)
- [Standalone hardware test](jetson/devicestatus.py)
- [Alienware one-shot client](alienware/monitor.py)
- [Live terminal monitor](alienware/live_monitor.py)

## API
GET /health, POST /echo and POST /studentData are retained in this separate Project 2 server. GET /system-info is new. Run only one server on port 8000. GPU and temperature fields may be null if tegrastats is unavailable or its output differs. RAM sizes use GiB (1024^3 bytes). Keep this unauthenticated API on a trusted local network; do not expose it to the internet.
