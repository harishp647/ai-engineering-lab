import requests

url = "http://192.168.1.170:8000/studentData"

payload = {
    "name": "John",
    "age": 25
}

response = requests.post(url, json=payload)

print(response.status_code)
print(response.json())