# Setup
Keep Project 2 and Project 5 running on Jetson. Verify:
```bash
curl http://127.0.0.1:8000/system-info
curl http://127.0.0.1:8002/health
```
On Alienware PowerShell:
```powershell
cd D:\0.AIProjects\GitHubData\ai-engineering-lab
git pull --ff-only origin main
cd project-08-mcp\alienware
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m unittest -v test_server
$env:JETSON_IP = "192.168.1.170"
.\.venv\Scripts\python.exe client.py
.\.venv\Scripts\python.exe client.py --tool get_system_info
.\.venv\Scripts\python.exe client.py --tool get_llm_health
.\.venv\Scripts\python.exe client.py --tool generate_text --prompt "Explain MCP in simple terms"
```
Use actual IP and remote name if changed. Client starts/stops server automatically. Expected: three discovered tool schemas, live metrics, health, generated answer. Check isError false. Tests not yet executed.
