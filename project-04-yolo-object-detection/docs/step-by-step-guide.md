# Setup

## 1. Jetson compatibility check (before installing)
```bash
cat /etc/nv_tegra_release
python3 --version
uname -m
free -h
```
JetPack version is not yet confirmed. Install NVIDIA's matching JetPack-compatible PyTorch and torchvision using the official instructions: https://docs.nvidia.com/deeplearning/frameworks/install-pytorch-jetson-platform/index.html . Do not blindly install desktop CUDA wheels or replace a working NVIDIA torch build. A compatible NVIDIA container is another option, but this guide uses a native environment. If matching torchvision is unavailable, stop and resolve compatibility first.

## 2. Pull code on Jetson
```bash
cd ~/ai-lab/GitHublab/ai-engineering-lab
git pull origin main
cd project-04-yolo-object-detection/jetson
python3 -m venv --system-site-packages .venv
source .venv/bin/activate
python check_cuda.py
```
If torch is missing or CUDA false, install the matching NVIDIA build in this environment or use an existing compatible environment. Verify torchvision imports and CUDA NMS support before proceeding. Keep Project 2 environment unchanged.

## 3. Install dependencies
Inspect the proposed install first:
```bash
python -m pip install --dry-run -r requirements.txt
```
If pip proposes replacing torch or torchvision, stop and resolve dependencies with compatible pinned versions. Otherwise install:
```bash
python -m pip install -r requirements.txt
python check_cuda.py
python -m uvicorn main:app --host 0.0.0.0 --port 8001
```
First startup downloads yolo11n.pt if not present; internet access required for download. Keep terminal open. For an explicit CPU-only diagnostic: YOLO_DEVICE=cpu python -m uvicorn main:app --host 0.0.0.0 --port 8001. GPU verification requires CUDA mode, not CPU mode.

## 4. Alienware PowerShell
```powershell
cd D:\0.AIProjects\GitHubData\ai-engineering-lab
git pull origin main
cd project-04-yolo-object-detection\alienware
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run dashboard.py --server.address 127.0.0.1 --server.port 8502
```
Open http://localhost:8502. Upload a photo containing a person, car, dog or other COCO class and click Detect objects. Alternatively run client.py with an image path. Swagger: http://192.168.1.170:8001/docs.

## 5. Monitor
Keep Project 2 on port 8000 and Project 3 on 8501. Observe GPU/RAM while detecting several images. A brief inference may finish between monitoring samples. No detection does not necessarily mean failure. Verify health, annotated image, labels, confidence, invalid image handling and CUDA mode.
