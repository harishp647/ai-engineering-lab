# Step-by-step setup

## Jetson (Linux)
1. Stop Project 1 Uvicorn with Ctrl+C. Keep its files unchanged.
2. Clone the private repository into a separate directory, or pull if already cloned. Authenticate using your own GitHub credentials (SSH or credential manager/token); never commit tokens.
```bash
cd ~
git clone https://github.com/harishp647/ai-engineering-lab.git
cd ai-engineering-lab/project-02-remote-monitoring/jetson
```
3. Reuse your active ai-lab environment or create a separate one:
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python devicestatus.py
tegrastats
```
Press Ctrl+C to stop tegrastats. If reusing an active environment, skip the venv creation and activation lines.
4. Run hostname -I to confirm your LAN address.
```bash
python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```
Keep the terminal open. In a second Jetson terminal: curl -i http://localhost:8000/system-info

## Alienware (PowerShell)
```powershell
cd D:\0.AIProjects\GitHubData\ai-engineering-lab
git pull
cd project-02-remote-monitoring\alienware
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
$env:JETSON_IP = "192.168.1.170"
python monitor.py
python live_monitor.py
```
Replace IP if hostname -I differs. Ctrl+C stops the live monitor. If activation is blocked, use .\.venv\Scripts\python.exe directly.

## Browser and API
Open http://192.168.1.170:8000/docs and execute GET /system-info. Or run curl.exe -i http://192.168.1.170:8000/system-info. Expect HTTP 200 and numeric CPU/RAM/disk fields; GPU fields can be null. No request body is needed. Compare against devicestatus.py and tegrastats; values fluctuate.
