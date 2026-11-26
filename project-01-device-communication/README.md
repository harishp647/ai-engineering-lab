# Project 1 — Alienware to Jetson communication

**Milestone:** The original project successfully returned HTTP 200 on the user's devices. This repository reconstructs that working example with clearer documentation and error handling.

## Goal
Send a message from a Windows Python client to a Linux FastAPI server over a trusted local network and receive JSON.

## Study guide
- [Step-by-step setup](docs/step-by-step-guide.md)
- [Architecture](docs/architecture.md)
- [Code explanation](docs/code-explanation.md)
- [Troubleshooting](docs/troubleshooting.md)
- [Revision notes and interview questions](docs/revision-notes.md)

## API contract
| Method | Path | Purpose |
|---|---|---|
| GET | /health | Verify server availability |
| POST | /echo | Send a JSON message and receive a reply |

## Testing the API without `client.py`
You can call both endpoints straight from the Alienware without running `client.py`. This is useful for checking that the server works before debugging the client.

> Replace `<JETSON_IP>` with your Jetson's LAN IP (for example `192.168.x.x`). Find it on the Jetson with `hostname -I`.

**Before you start:**
- The Jetson server is running with `python -m uvicorn main:app --host 0.0.0.0 --port 8000`.
- Both devices are on the same network.
- `http://<JETSON_IP>:8000/health` opens in the Alienware's browser and returns `{"status":"online", ...}`.

### Why the browser address bar doesn't work for `/echo`
Typing a URL in the address bar always sends a **GET** request. `/echo` only accepts **POST** with a JSON body, so opening `http://<JETSON_IP>:8000/echo` returns:

```json
{"detail": "Method Not Allowed"}
```

This 405 error confirms the server is reachable; you just need to use the right method. Pick one of the options below.

### Method 1: Swagger UI in the browser (recommended)
FastAPI generates an interactive docs page for every endpoint automatically. Open:

```
http://<JETSON_IP>:8000/docs
```

1. Expand the green **POST /echo** endpoint.
2. Click **Try it out**.
3. Replace the example request body with your message:
   ```json
   {
     "message": "Hello Jetson, this is my Alienware!"
   }
   ```
4. Click **Execute**.
5. Scroll to **Server response**. You should see **Code 200** and the JSON reply. Swagger also shows the equivalent `curl` command it sent, which is a handy way to learn the syntax.

> `http://<JETSON_IP>:8000/redoc` shows the same API as read-only documentation, and `http://<JETSON_IP>:8000/openapi.json` shows the raw OpenAPI schema behind both pages.

### Method 2: Windows Command Prompt (`curl`)
Windows 10/11 includes `curl.exe`. In **Command Prompt** (`cmd.exe`), run:

```bat
curl -X POST "http://<JETSON_IP>:8000/echo" -H "Content-Type: application/json" -d "{\"message\":\"Hello Jetson Nano!\"}"
```

- `-X POST` sets the HTTP method.
- `-H "Content-Type: application/json"` tells FastAPI the body is JSON.
- `-d "..."` is the body. Inside `cmd.exe` the inner double quotes must be escaped as `\"`.

### Method 3: PowerShell (`Invoke-RestMethod`)
In Windows PowerShell 5.1, `curl` is an alias for `Invoke-WebRequest`, so the Command Prompt syntax above fails there. Use the native cmdlet instead. It reuses the same `JETSON_IP` variable as `client.py`:

```powershell
$env:JETSON_IP = '<JETSON_IP>'
$body = @{ message = 'Hello Jetson Nano!' } | ConvertTo-Json
Invoke-RestMethod -Method Post -Uri "http://${env:JETSON_IP}:8000/echo" -ContentType 'application/json' -Body $body
```

The braces in `${env:JETSON_IP}` matter. Without them, PowerShell reads `:8000` as part of the variable name and the URL comes out empty.

`Invoke-RestMethod` parses the JSON reply into an object and prints each field. To use real curl from PowerShell, call `curl.exe` explicitly.

### Expected response
All three methods should return HTTP **200** with:

```json
{
  "device": "Jetson Orin Nano",
  "received_message": "Hello Jetson Nano!",
  "response": "Hello Alienware! Message received successfully."
}
```

`received_message` echoes back exactly what you sent, which proves the message made the round trip.

### Common errors
| What you see | Cause | Fix |
|---|---|---|
| `405 Method Not Allowed` | A GET request was sent to `/echo` (for example, from the address bar) | Use POST via Swagger, `curl`, or PowerShell |
| `422 Unprocessable Entity` | The body is missing `"message"`, it isn't text, or the body isn't valid JSON | Send `{"message": "..."}` with `Content-Type: application/json` |
| Connection refused / timed out | The server is stopped, the IP is wrong, it is bound to `127.0.0.1`, or a firewall is blocking port 8000 | See [Troubleshooting](docs/troubleshooting.md) |
| `Invoke-WebRequest: A parameter cannot be found that matches parameter name 'X'` | The Command Prompt `curl` syntax was run in PowerShell | Use Method 3, or `curl.exe` |

### `/health` vs `/echo`
| Property | Health endpoint | Echo endpoint |
|---|---|---|
| HTTP method | GET | POST |
| URL | `/health` | `/echo` |
| Request body | Not required | Required (`{"message": "..."}`) |
| Purpose | Check server status | Send a message and get a reply |
| Browser address bar | Yes | No (returns 405) |
| Swagger UI (`/docs`) | Yes | Yes |
| `curl` | `curl http://<JETSON_IP>:8000/health` | `curl -X POST ... -d ...` |
| Python `requests` | `requests.get(url)` | `requests.post(url, json=payload)` |
| FastAPI decorator | `@app.get('/health')` | `@app.post('/echo')` |
| Spring Boot equivalent | `@GetMapping` | `@PostMapping` |

This is a networking foundation for future AI inference, not an AI model itself.
