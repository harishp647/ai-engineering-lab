"""
Alienware client: sends a message to the Jetson server and prints the reply.

Before running, tell the script where the Jetson is (PowerShell):
    $env:JETSON_IP = '<JETSON_IP>'
    python client.py
"""

import os          # Read settings from environment variables
import sys         # Stop the script early with a message
import requests    # Send HTTP requests (like a browser, but from Python)

# Step 1: Get the Jetson's IP address from the environment.
# We don't hardcode it, so no real IP ends up in the code or on GitHub.
JETSON_IP = os.getenv('JETSON_IP')
if not JETSON_IP:
    sys.exit("JETSON_IP is not set. Run: $env:JETSON_IP = '<your Jetson LAN IP>'")

# Step 2: Build the address of the /echo endpoint and the message to send.
url = f'http://{JETSON_IP}:8000/echo'
payload = {'message': 'Hello Jetson, this is my Alienware!'}

try:
    # Step 3: Send the message as JSON.
    # timeout=10 means give up after 10 seconds instead of hanging forever.
    response = requests.post(url, json=payload, timeout=10)

    # Step 4: Show the raw result first; this helps with debugging.
    print('HTTP status:', response.status_code)   # 200 means success
    print('Response body:', response.text)

    # Step 5: Stop here if the server returned an error (4xx or 5xx).
    response.raise_for_status()

    # Step 6: Turn the JSON reply into a Python dict and print each field.
    result = response.json()
    print('Device:', result['device'])
    print('Message received:', result['received_message'])
    print('Response:', result['response'])

except (requests.exceptions.RequestException, KeyError) as error:
    # Network problems (wrong IP, server off, firewall), HTTP errors,
    # or a reply missing an expected field all end up here.
    print('Request failed:', error)
