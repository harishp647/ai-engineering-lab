import os
import io
import threading
import base64
from contextlib import asynccontextmanager
from fastapi import FastAPI, File, UploadFile, HTTPException
from PIL import Image, ImageOps, UnidentifiedImageError
import torch
from ultralytics import YOLO

DEVICE = os.getenv("YOLO_DEVICE", "0")
MODEL = os.getenv("YOLO_MODEL", "yolo11n.pt")
MAX_BYTES = 10 * 1024 * 1024
Image.MAX_IMAGE_PIXELS = 20_000_000
lock = threading.Lock()

@asynccontextmanager
async def lifespan(app):
    if DEVICE != "cpu" and not torch.cuda.is_available():
        raise RuntimeError("CUDA unavailable. Install JetPack-compatible PyTorch or explicitly set YOLO_DEVICE=cpu.")
    app.state.model = YOLO(MODEL)
    yield

app = FastAPI(lifespan=lifespan)

@app.get("/health")
def health():
    return {"status": "online", "model": MODEL, "device": DEVICE,
            "cuda_available": torch.cuda.is_available()}

@app.post("/detect")
def detect(file: UploadFile = File(...)):
    raw = file.file.read(MAX_BYTES + 1)
    if len(raw) > MAX_BYTES:
        raise HTTPException(413, "Image exceeds 10 MiB")
    try:
        with Image.open(io.BytesIO(raw)) as source:
            if source.width * source.height > 20_000_000:
                raise HTTPException(413, "Image exceeds 20 megapixels")
            image = ImageOps.exif_transpose(source).convert("RGB")
    except (UnidentifiedImageError, OSError, Image.DecompressionBombError):
        raise HTTPException(400, "Invalid or oversized image")
    with lock:
        result = app.state.model.predict(image, device=DEVICE, imgsz=640,
                                         conf=0.25, verbose=False)[0]
        detections = []
        for box in result.boxes:
            class_id = int(box.cls.item())
            detections.append({
                "label": result.names[class_id],
                "confidence": round(float(box.conf.item()), 4),
                "xyxy": [round(v, 2) for v in box.xyxy[0].tolist()]
            })
        annotated = Image.fromarray(result.plot()[:, :, ::-1])
        buffer = io.BytesIO()
        annotated.save(buffer, format="JPEG")
    return {"model": MODEL, "device": DEVICE, "count": len(detections),
            "detections": detections, "inference_ms": result.speed.get("inference"),
            "annotated_image_base64": base64.b64encode(buffer.getvalue()).decode("ascii")}
