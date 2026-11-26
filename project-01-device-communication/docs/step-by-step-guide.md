# Step-by-step setup

## 1. Jetson (Linux)
Copy the jetson files to your Jetson, then open a terminal in that directory. Alternatively use your existing ~/ai-lab/jetson-server directory after backing up main.py. Both devices should be on the same trusted LAN.

```bash
hostname -I
python3 -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
python -m uvicorn main:app --host 0.0.0.0 --port 8000
```
Reuse an existing virtual environment instead of recreating it. If venv creation fails because ensurepip is unavailable, install the Ubuntu python3-venv package. Keep the server terminal open. The host flag listens on network interfaces; do not forward port 8000 to the internet.

## 2. Alienware (Windows PowerShell)
Copy the alienware files into your Windows project directory, then navigate there. For example, if copied to C:\ai-lab:

```powershell
cd C:\ai-lab
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Test-NetConnection 192.168.1.170 -Port 8000
```
Reuse your existing venv if present. Replace the example IP with the actual Jetson LAN IP. Open http://192.168.1.170:8000/health in a browser; expect status online. Open /docs, expand POST /echo, select Try it out, enter {"message":"Hello Jetson!"} and Execute.

```powershell
$env:JETSON_IP = '192.168.1.170'
python client.py
```
Expected output (illustrative):
```
HTTP status: 200
Response body: {"device":"Jetson Orin Nano","received_message":"Hello Jetson, this is my Alienware!","response":"Hello Alienware! Message received successfully."}
Device: Jetson Orin Nano
Message received: Hello Jetson, this is my Alienware!
Response: Hello Alienware! Message received successfully.
```
Stop the server with Ctrl+C when finished. No cloud account or AI API key is required.
