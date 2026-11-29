import os
import requests
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()
LLM_URL = "http://127.0.0.1:8080"
MODEL = os.getenv("LOCAL_MODEL", "local-qwen")

class Prompt(BaseModel):
    prompt: str = Field(min_length=1, max_length=2000)
    max_tokens: int = Field(default=128, ge=1, le=256)
    temperature: float = Field(default=0.3, ge=0, le=1)

@app.get("/health")
def health():
    try:
        r = requests.get(f"{LLM_URL}/health", timeout=5)
        r.raise_for_status()
    except requests.RequestException:
        raise HTTPException(503, "Local model server unavailable")
    return {"status": "online", "model": MODEL}

@app.post("/generate")
def generate(data: Prompt):
    if not data.prompt.strip():
        raise HTTPException(422, "Prompt cannot be blank")
    payload = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": "You are a helpful assistant. Be concise and admit uncertainty."},
            {"role": "user", "content": data.prompt}
        ],
        "max_tokens": data.max_tokens,
        "temperature": data.temperature,
        "stream": False
    }
    try:
        r = requests.post(f"{LLM_URL}/v1/chat/completions", json=payload, timeout=180)
        r.raise_for_status()
        result = r.json()
        answer = result["choices"][0]["message"]["content"]
    except requests.Timeout:
        raise HTTPException(504, "Local model timed out")
    except (requests.RequestException, ValueError, KeyError, IndexError, TypeError):
        raise HTTPException(502, "Local model request failed; check llama.cpp logs")
    return {"model": MODEL, "answer": answer, "usage": result.get("usage", {}),
            "finish_reason": result["choices"][0].get("finish_reason")}
