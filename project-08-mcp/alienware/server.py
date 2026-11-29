import os
import requests
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("jetson-tools")
IP = os.getenv("JETSON_IP", "192.168.1.170")

@mcp.tool()
def get_system_info() -> dict:
    """Read live Jetson CPU, GPU, RAM, disk and temperature metrics."""
    r = requests.get(f"http://{IP}:8000/system-info", timeout=15)
    r.raise_for_status()
    return r.json()

@mcp.tool()
def get_llm_health() -> dict:
    """Check whether the Jetson local LLM gateway is available."""
    r = requests.get(f"http://{IP}:8002/health", timeout=10)
    r.raise_for_status()
    return r.json()

@mcp.tool()
def generate_text(prompt: str) -> dict:
    """Generate text using the local Jetson language model."""
    if not prompt.strip() or len(prompt) > 2000:
        raise ValueError("Prompt must contain 1–2000 characters")
    r = requests.post(f"http://{IP}:8002/generate",
        json={"prompt": prompt, "max_tokens": 256, "temperature": 0.1}, timeout=200)
    r.raise_for_status()
    return r.json()

if __name__ == "__main__":
    mcp.run(transport="stdio")
