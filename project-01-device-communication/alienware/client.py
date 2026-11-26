import os
import requests

JETSON_IP = os.getenv('JETSON_IP', '192.168.1.170')
url = f'http://{JETSON_IP}:8000/echo'
payload = {'message': 'Hello Jetson, this is my Alienware!'}

try:
    response = requests.post(url, json=payload, timeout=10)
    print('HTTP status:', response.status_code)
    print('Response body:', response.text)
    response.raise_for_status()
    result = response.json()
    print('Device:', result['device'])
    print('Message received:', result['received_message'])
    print('Response:', result['response'])
except (requests.exceptions.RequestException, KeyError) as error:
    print('Request failed:', error)
