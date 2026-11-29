# Step-by-step setup

## Jetson terminal 1
Reuse Project 5. Stop YOLO if memory is tight. If llama.cpp is already running correctly, skip starting it again.
```bash
cd ~/ai-lab/GitHublab/ai-engineering-lab/project-05-local-llm/jetson/llama.cpp
./build/bin/llama-server -m models/qwen2.5-1.5b-instruct-q4_k_m.gguf --alias local-qwen --host 127.0.0.1 --port 8080 -ngl 99 -c 2048 -np 1
```
## Jetson terminal 2
```bash
cd ~/ai-lab/GitHublab/ai-engineering-lab/project-05-local-llm/jetson
source .venv/bin/activate
python -m uvicorn main:app --host 0.0.0.0 --port 8002
```
In a separate terminal: curl http://127.0.0.1:8002/health

## Alienware PowerShell
```powershell
cd D:\0.AIProjects\GitHubData\ai-engineering-lab
git pull --ff-only origin main
cd project-06-rag\alienware
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install torch --index-url https://download.pytorch.org/whl/cpu
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m unittest -v test_rag
.\.venv\Scripts\python.exe -m streamlit run dashboard.py --server.address 127.0.0.1 --server.port 8504
```
If your remote is upstream rather than origin, use git pull --ff-only upstream main. Open http://localhost:8504 and confirm Jetson IP. Upload a trusted text PDF, click Build document index (first run downloads embedding model), then ask a question.

## Acceptance tests
Create a PDF using a text editor's print-to-PDF feature containing: "The fictional Atlas project uses port 9123. Its owner is Maya." Ask "Which port does Atlas use?" Expect 9123 and page evidence. Ask "What is Atlas's budget?" Expect an insufficient-evidence answer. Inspect evidence, not just the answer. Replace PDF and confirm index rebuild required. Try a scanned PDF and confirm clear error. Record latency and GPU logs. These tests are instructions, not executed results.
