import os
import sys
import base64
from pathlib import Path
import requests
from mcp.server.fastmcp import FastMCP

import importlib.util
spec = importlib.util.spec_from_file_location("project8_tools", Path(__file__).resolve().parents[2] / "project-08-mcp" / "alienware" / "server.py")
legacy = importlib.util.module_from_spec(spec)
spec.loader.exec_module(legacy)
monitor, health, generate = legacy.get_system_info, legacy.get_llm_health, legacy.generate_text

mcp = FastMCP("distributed-assistant")
IP = os.environ.get("JETSON_IP", "192.168.1.170")

@mcp.tool()
def get_system_info() -> dict:
    """Read live Jetson hardware metrics."""
    return monitor()

@mcp.tool()
def get_llm_health() -> dict:
    """Check local LLM availability."""
    return health()

@mcp.tool()
def generate_text(prompt: str) -> dict:
    """Answer a general question or a grounded document prompt."""
    return generate(prompt)

@mcp.tool()
def detect_objects(image_base64: str) -> dict:
    """Detect objects in an uploaded image."""
    if len(image_base64) > 14 * 1024 * 1024:
        raise ValueError("Image too large")
    raw = base64.b64decode(image_base64, validate=True)
    if not raw or len(raw) > 10 * 1024 * 1024:
        raise ValueError("Image must be 1 byte to 10 MiB")
    r = requests.post(f"http://{IP}:8001/detect", files={"file": ("image", raw, "application/octet-stream")}, timeout=120)
    r.raise_for_status()
    return r.json()

if __name__ == "__main__":
    mcp.run(transport="stdio")
