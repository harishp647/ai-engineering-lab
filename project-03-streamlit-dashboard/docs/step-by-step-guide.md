# Setup guide

## 1. Jetson
Activate your existing ai-lab environment using its actual activation path. From the Project 2 jetson directory:
```bash
cd ~/ai-lab/GitHublab/ai-engineering-lab/project-02-remote-monitoring/jetson
python3 -m uvicorn main:app --host 0.0.0.0 --port 8000
```
Keep the terminal open. If already running, do not start another server. Confirm hostname -I and GET /system-info. No Streamlit installation on Jetson.

## 2. Alienware PowerShell
```powershell
cd D:\0.AIProjects\GitHubData\ai-engineering-lab
git pull origin main
cd project-03-streamlit-dashboard\alienware
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run dashboard.py --server.address 127.0.0.1
```
Open http://localhost:8501. If Python 3.14 dependency installation fails, use an installed Python 3.12 or 3.13 (py -0p lists versions) to create a fresh environment. Do not overwrite an existing environment without checking it.

## 3. Test
Enter Jetson IP (default 192.168.1.170). Verify connection, eight metrics and CPU count. Wait for multiple samples to see charts. Disable automatic refresh and click Refresh now. Clear history. Stop Jetson server briefly to verify error handling, then restart. Ctrl+C stops Streamlit. Values are live samples, not guaranteed instantaneous readings.
