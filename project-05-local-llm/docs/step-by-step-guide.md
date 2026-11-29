# Setup

## Jetson prerequisites
Stop Project 4 Uvicorn with Ctrl+C. Check free -h, df -h, cat /etc/nv_tegra_release, /usr/local/cuda/bin/nvcc --version. Target JetPack 6.2 CUDA 12.6. Do not modify Project 4 PyTorch or CUDA drivers. Build llama.cpp separately.

```bash
cd ~/ai-lab/GitHublab/ai-engineering-lab
git pull origin main
cd project-05-local-llm/jetson
sudo apt update
sudo apt install -y build-essential cmake git curl libcurl4-openssl-dev
git clone https://github.com/ggml-org/llama.cpp.git
cd llama.cpp
git rev-parse HEAD
cmake -S . -B build -DGGML_CUDA=ON -DCMAKE_CUDA_ARCHITECTURES=87 -DCMAKE_CUDA_COMPILER=/usr/local/cuda/bin/nvcc
cmake --build build --config Release -j2
```
Upstream source is not pinned yet; record the commit. If build fails, share the first compiler error; do not upgrade JetPack blindly. If memory is low use -j1. If directory exists reuse it rather than cloning again.

## Download model and start inference server
From llama.cpp directory:
```bash
mkdir -p models
curl -fL --retry 3 https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/resolve/main/qwen2.5-1.5b-instruct-q4_k_m.gguf -o models/qwen2.5-1.5b-instruct-q4_k_m.gguf
./build/bin/llama-server -m models/qwen2.5-1.5b-instruct-q4_k_m.gguf --alias local-qwen --host 127.0.0.1 --port 8080 -ngl 99 -c 2048 -np 1
```
Model URL and build compatibility need device verification. If download fails inspect official model repo https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF . Check logs for CUDA device and layers offloaded. Keep server terminal open. In another terminal: curl http://127.0.0.1:8080/health . For CPU diagnostic use -ngl 0 instead, not as proof of GPU acceleration.

## Start gateway in another Jetson terminal
```bash
cd ~/ai-lab/GitHublab/ai-engineering-lab/project-05-local-llm/jetson
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m uvicorn main:app --host 0.0.0.0 --port 8002
```
Test in another terminal:
```bash
curl http://127.0.0.1:8002/health
curl -X POST http://127.0.0.1:8002/generate -H 'Content-Type: application/json' -d '{"prompt":"Explain REST API in two sentences.","max_tokens":128}'
```

## Alienware PowerShell
```powershell
cd D:\0.AIProjects\GitHubData\ai-engineering-lab
git pull origin main
cd project-05-local-llm\alienware
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run dashboard.py --server.address 127.0.0.1 --server.port 8503
```
Open http://localhost:8503 . Set Jetson IP if changed. Try explaining Java HashMap or FastAPI. CLI alternative: .\.venv\Scripts\python.exe client.py . Monitor RAM and GPU using Project 3. Do not run YOLO simultaneously until memory headroom is verified.
