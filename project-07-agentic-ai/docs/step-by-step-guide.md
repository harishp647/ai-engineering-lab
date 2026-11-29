# Setup
## Jetson
Keep Project 5 llama.cpp and FastAPI running as in Project 5 guide. Check curl http://127.0.0.1:8002/health.
Start Project 2 in its existing environment:
```bash
cd ~/ai-lab/GitHublab/ai-engineering-lab/project-02-remote-monitoring/jetson
# Activate the existing Project 2 environment first.
python3 -m uvicorn main:app --host 0.0.0.0 --port 8000
```
Check curl http://127.0.0.1:8000/system-info in another terminal.
Optional vision: check free -h first; use the working JetPack-compatible Project 4 environment, not a new pip install.
```bash
cd ~/ai-lab/GitHublab/ai-engineering-lab/project-04-yolo-object-detection/jetson
source .venv/bin/activate
python -m uvicorn main:app --host 0.0.0.0 --port 8001
```
Check curl http://127.0.0.1:8001/health. Do not start duplicate servers. If memory is insufficient, stop YOLO; test vision separately with manual override and LLM stopped.

## Alienware PowerShell
```powershell
cd D:\0.AIProjects\GitHubData\ai-engineering-lab
git pull --ff-only origin main
cd project-07-agentic-ai\alienware
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install torch --index-url https://download.pytorch.org/whl/cpu
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m unittest -v test_agent
.\.venv\Scripts\python.exe -m streamlit run dashboard.py --server.address 127.0.0.1 --server.port 8505
```
Use upstream instead of origin if that is your remote. Open http://localhost:8505.
## Acceptance tests
Auto mode: ask "What is my Jetson CPU temperature?" expect monitor and actual metrics. Ask "Explain recursion" without PDF expect general. Upload/index Project 6 PDF, ask "According to the PDF, which port does Atlas use?" expect rag, 9123 and evidence. Upload image and ask "Detect objects in this image" expect vision if service running. Try missing PDF with rag override; expect error. Stop a service and verify clear failure. Compare automatic routing against expected labels; manual override is not proof of automatic routing. Record results and latency. Tests have not been executed by the author.
