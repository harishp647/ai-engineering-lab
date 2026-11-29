import os
import requests

def generate(prompt, ip=None, max_tokens=128, temperature=0.3):
    ip = ip or os.getenv("JETSON_IP", "192.168.1.170")
    response = requests.post(f"http://{ip}:8002/generate",
        json={"prompt": prompt, "max_tokens": max_tokens, "temperature": temperature},
        timeout=200)
    response.raise_for_status()
    return response.json()

if __name__ == "__main__":
    while True:
        prompt = input("Prompt (or exit): ").strip()
        if prompt.lower() == "exit":
            break
        if not prompt:
            continue
        try:
            result = generate(prompt)
            print(result["answer"])
            print("Token usage:", result["usage"])
        except (requests.RequestException, ValueError, KeyError) as error:
            print("Request failed:", error)
