# Code explanation in simple terms

YOLO (You Only Look Once) detects multiple objects in an image. A pretrained model already learned patterns from training data; inference uses those patterns without retraining. YOLO11n is a small model chosen to reduce memory demand.

## Jetson
lifespan loads the model once when FastAPI starts, like a Spring singleton initialized at startup. torch.cuda.is_available checks GPU support. DEVICE=0 selects the first CUDA GPU; cpu is explicit fallback.
UploadFile receives multipart form data, similar to Spring MultipartFile. read limits the input to 10 MiB; Pillow opens and converts it to RGB. BytesIO acts like Java ByteArrayInputStream. Image dimensions are limited to 20 megapixels.
model.predict resizes for inference (imgsz=640) and filters detections below confidence 0.25. Confidence is a model score, not a guarantee of correctness. The lock prevents concurrent model calls.
Each box contains cls (class index), conf (score) and xyxy (left, top, right, bottom pixel coordinates in original image). names maps class IDs to labels. item converts a single tensor value into a Python scalar; tolist converts a tensor to a list.
result.plot draws labels and boxes in BGR order. [:,:,::-1] reverses channels to RGB for Pillow. JPEG bytes are encoded as base64 so they can travel in JSON; this is encoding, not encryption. result.speed inference is model inference timing, not total HTTP latency.

## Alienware
requests.post sends the image as multipart form data. raise_for_status checks HTTP errors. Streamlit displays the original image and sends it only on button click. base64.b64decode reconstructs JPEG bytes for display. The CLI saves detected.jpg locally.

## Dry run (illustrative)
Upload dog.jpg → Jetson validates → model predicts dog with confidence 0.91 and box [20,30,250,300] → draws box → JSON returned → Alienware displays image and table. Actual results vary.
