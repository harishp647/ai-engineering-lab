# Setup
Start existing Jetson services as needed (see their own guides). Verify ports 8000, 8001, 8002. Reuse existing working llama.cpp command.
On Alienware PowerShell:
```powershell
cd D:\0.AIProjects\GitHubData\ai-engineering-lab
git pull --ff-only origin main
cd project-09-distributed-ai-assistant\alienware
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install torch --index-url https://download.pytorch.org/whl/cpu
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m unittest -v test_assistant
.\.venv\Scripts\python.exe -m streamlit run dashboard.py --server.address 127.0.0.1 --server.port 8506
```
First embedding model download needs internet. Set actual Jetson IP in sidebar. Try manual routes first, then auto. Keep services running. No tests have been executed yet.
