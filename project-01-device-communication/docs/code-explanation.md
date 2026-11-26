# Code explanation

## Jetson: main.py
| Code | Meaning | Java analogy |
|---|---|---|
| `from fastapi import FastAPI` | Import web framework | Spring Boot imports |
| `from pydantic import BaseModel` | Import request validation base class | DTO and validation |
| `app = FastAPI()` | Create application | Spring application setup |
| `class EchoRequest(BaseModel)` | Define request schema | Request DTO |
| `message: str` | Require a string message | String field |
| `@app.get('/health')` | Route GET requests | @GetMapping |
| `def health()` | Function called for health requests | Controller method |
| `@app.post('/echo')` | Route POST requests | @PostMapping |
| `def echo(data: EchoRequest)` | Receive validated body | @RequestBody DTO |
| `data.message` | Read submitted message | DTO getter |
| `return {...}` | Return dictionary serialized as JSON | Return Map or DTO |

## Alienware: client.py
| Code | Meaning |
|---|---|
| `import os` | Read environment configuration |
| `import sys` | Exit with a message when configuration is missing |
| `import requests` | HTTP client library |
| `os.getenv('JETSON_IP')` | Read the Jetson IP from the environment (no hardcoded IP) |
| `sys.exit(...)` | Stop early with a hint if JETSON_IP is unset |
| `f'http://{JETSON_IP}:8000/echo'` | Insert IP into URL |
| `payload = {...}` | Create request dictionary |
| `requests.post(..., json=payload, timeout=10)` | Serialize JSON and send POST with a timeout |
| `response.status_code` | HTTP result code |
| `response.text` | Raw response body |
| `response.raise_for_status()` | Raise exception for HTTP 4xx/5xx before reading fields |
| `response.json()` | Parse response JSON into Python values |
| `result['device']` | Retrieve dictionary value, like Java Map.get (but missing keys raise KeyError) |
| `except ...` | Handle HTTP/network errors and missing keys |

GET retrieves data; POST submits data. The same URL path can support different methods, but only if registered on the server.
