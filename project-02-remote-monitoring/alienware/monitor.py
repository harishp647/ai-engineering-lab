import os
import requests

JETSON_IP = os.getenv("JETSON_IP", "192.168.1.170")
URL = f"http://{JETSON_IP}:8000/system-info"

def fetch_metrics():
    response = requests.get(URL, timeout=15)
    response.raise_for_status()
    return response.json()

def print_metrics(data):
    for key, value in data.items():
        print(f"{key}: {value if value is not None else 'Unavailable'}")

if __name__ == "__main__":
    try:
        print_metrics(fetch_metrics())
    except (requests.RequestException, ValueError) as error:
        print("Request failed:", error)
        raise SystemExit(1)
