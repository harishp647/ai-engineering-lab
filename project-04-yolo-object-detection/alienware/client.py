import argparse
import base64
import os
from pathlib import Path
import requests

def detect(image_path, ip):
    with open(image_path, "rb") as image:
        response = requests.post(f"http://{ip}:8001/detect",
                                 files={"file": (Path(image_path).name, image)},
                                 timeout=120)
    response.raise_for_status()
    return response.json()

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("image")
    parser.add_argument("--ip", default=os.getenv("JETSON_IP", "192.168.1.170"))
    args = parser.parse_args()
    data = detect(args.image, args.ip)
    for item in data["detections"]:
        print(item)
    Path("detected.jpg").write_bytes(base64.b64decode(data["annotated_image_base64"]))
    print("Objects:", data["count"], "| Saved detected.jpg")
