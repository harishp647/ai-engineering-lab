from fastapi import FastAPI
from pydantic import BaseModel
import psutil
import subprocess
import re

app = FastAPI()

class EchoRequest(BaseModel):
    message: str

class Student(BaseModel):
    name: str
    age: int

@app.get("/health")
def health():
    return {"status": "online", "device": "Jetson Orin Nano"}

@app.post("/echo")
def echo(data: EchoRequest):
    return {"device": "Jetson Orin Nano", "received_message": data.message,
            "response": "Hello Alienware! Message received successfully."}

@app.post("/studentData")
def student_data(data: Student):
    return {"name": data.name, "age": data.age,
            "message": "Student data received successfully!"}

def get_jetson_stats():
    stats = {"gpu_usage_percent": None, "cpu_temperature_c": None,
             "gpu_temperature_c": None}
    try:
        with subprocess.Popen(["tegrastats", "--interval", "1000"],
                              stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                              text=True) as process:
            try:
                output, _ = process.communicate(timeout=2.5)
            except subprocess.TimeoutExpired:
                process.kill()
                output, _ = process.communicate()
    except OSError:
        return stats
    patterns = {"gpu_usage_percent": r"GR3D_FREQ\s+(\d+)%",
                "cpu_temperature_c": r"cpu@([\d.]+)C",
                "gpu_temperature_c": r"gpu@([\d.]+)C"}
    for key, pattern in patterns.items():
        matches = re.findall(pattern, output or "")
        if matches:
            stats[key] = float(matches[-1])
    return stats

@app.get("/system-info")
def system_info():
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage("/")
    return {"device": "Jetson Orin Nano", "status": "online",
            "cpu_usage_percent": cpu, "cpu_cores": psutil.cpu_count(),
            "ram_total_gib": round(memory.total / 1024**3, 2),
            "ram_used_gib": round(memory.used / 1024**3, 2),
            "ram_usage_percent": memory.percent,
            "disk_usage_percent": disk.percent, **get_jetson_stats()}
