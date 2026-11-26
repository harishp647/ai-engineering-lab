import os
import time
from datetime import datetime
import requests
from monitor import fetch_metrics, print_metrics

def main():
    try:
        while True:
            try:
                data = fetch_metrics()
                os.system("cls" if os.name == "nt" else "clear")
                print("Updated:", datetime.now().isoformat(timespec="seconds"))
                print_metrics(data)
            except (requests.RequestException, ValueError) as error:
                print("Request failed:", error)
            time.sleep(5)
    except KeyboardInterrupt:
        print("\nMonitoring stopped.")

if __name__ == "__main__":
    main()
