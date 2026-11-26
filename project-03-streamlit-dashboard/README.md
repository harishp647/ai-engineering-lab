# Project 3 — Real-Time Jetson Monitoring Dashboard

Status: implementation ready; hardware and browser testing pending.

Run Streamlit on Alienware and reuse Project 2's Jetson GET /system-info API. No Jetson code changes are required.

Features: CPU/GPU/RAM/disk metrics, temperatures, automatic and manual refresh, rolling charts, connection errors, RAM warning, raw JSON and configurable IP. Missing GPU readings display as Unavailable rather than zero.

- [Setup guide](docs/step-by-step-guide.md)
- [Architecture](docs/architecture.md)
- [Code explanation](docs/code-explanation.md)
- [Troubleshooting](docs/troubleshooting.md)
- [Revision notes](docs/revision-notes.md)
- [Dashboard source](alienware/dashboard.py)

Keep the API on a trusted LAN. This is a learning dashboard, not a production monitoring system.
