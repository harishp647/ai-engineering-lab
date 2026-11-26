# Step-by-step setup

> **About IP addresses in this guide:** `<JETSON_IP>` is a placeholder for your Jetson's
> private LAN address (usually something like `192.168.x.x` or `10.x.x.x`). Substitute your own
> value when running commands, and never commit a real address to the repository.

## 0. Prerequisites
| Device | Role | Needs |
|---|---|---|
| Jetson (Linux) | Server — runs `jetson/main.py` with FastAPI + Uvicorn | Python 3, `python3-venv` |
| Alienware (Windows) | Client — runs `alienware/client.py` with `requests` | Python 3, PowerShell |

Both devices must be on the **same trusted LAN** (same router / subnet). No cloud account or AI API key is required.

## 1. Jetson — start the server

### 1.1 Find the Jetson's LAN IP
```bash
hostname -I
```
The first address in the output is usually the LAN IP. Write it down; this is your `<JETSON_IP>`.

### 1.2 Set up the environment
Copy the `jetson/` folder to the Jetson (or use your existing `~/ai-lab/jetson-server` directory after backing up `main.py`), then:

```bash
cd jetson
python3 -m venv venv              # skip if venv/ already exists
source venv/bin/activate
python -m pip install -r requirements.txt   # installs fastapi, uvicorn
```
If `venv` creation fails because `ensurepip` is unavailable, install it with `sudo apt install python3-venv`.

### 1.3 Run the server
```bash
python -m uvicorn main:app --host 0.0.0.0 --port 8000
```
- `--host 0.0.0.0` listens on all network interfaces, so the Alienware can reach it (the default `127.0.0.1` only accepts local connections).
- Keep this terminal open; the server stops when it closes.
- **Do not** port-forward 8000 on your router. This server has no authentication.

**During development** add `--reload` so the server restarts automatically when you save `main.py`:
```bash
python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```
Leave `--reload` off for long-running use; it watches files and uses extra resources.

### 1.4 Reference session (actual run, addresses masked)
This is a real working session from the existing `~/ai-lab/jetson-server` directory. Personal details are replaced with placeholders:
`<user>@<jetson-host>` = shell prompt, `<JETSON_IP>` = Jetson LAN IP, `<CLIENT_IP>` = Alienware LAN IP, `<DOCKER_BRIDGE_IP>` and `<IPv6_ADDR_n>` = other interfaces.

```console
<user>@<jetson-host>:~$ cd ~/ai-lab/jetson-server/
(ai-lab) <user>@<jetson-host>:~/ai-lab/jetson-server$ source venv/bin/activate
(venv) <user>@<jetson-host>:~/ai-lab/jetson-server$ hostname -I
<JETSON_IP> <DOCKER_BRIDGE_IP> <IPv6_ADDR_1> <IPv6_ADDR_2>
(venv) <user>@<jetson-host>:~/ai-lab/jetson-server$ uvicorn main:app --host 0.0.0.0 --port 8000 --reload
INFO:     Will watch for changes in these directories: ['/home/<user>/ai-lab/jetson-server']
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [<PID>] using StatReload
INFO:     Started server process [<PID>]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     <CLIENT_IP>:<PORT> - "GET /health HTTP/1.1" 200 OK
INFO:     <CLIENT_IP>:<PORT> - "GET /favicon.ico HTTP/1.1" 404 Not Found
INFO:     <CLIENT_IP>:<PORT> - "POST /echo HTTP/1.1" 200 OK
```

How to read it:

| Output | Meaning |
|---|---|
| `(ai-lab)` then `(venv)` prompt prefix | A conda/base env named `ai-lab` was active; `source venv/bin/activate` switched to the project venv. Run `conda deactivate` first if you want only `(venv)`. |
| `hostname -I` lists several addresses | Use the **first IPv4 address on your LAN subnet** as `<JETSON_IP>`. `172.17.0.1`-style addresses belong to the Docker bridge and are **not** reachable from the Alienware; the IPv6 entries are not used by this project. |
| `Uvicorn running on http://0.0.0.0:8000` | Server is listening on all interfaces. `0.0.0.0` is a bind address, not one to type into a browser — use `<JETSON_IP>`. |
| `Started reloader process ... StatReload` | `--reload` is active; edits to `main.py` restart the server. |
| `Application startup complete.` | Server is ready. Move to the Alienware steps. |
| `<CLIENT_IP> ... "GET /health" 200 OK` | The Alienware browser reached `/health` — network path works. |
| `"GET /favicon.ico" 404 Not Found` | The browser automatically asked for a tab icon. **Harmless**; the API does not serve one. |
| `<CLIENT_IP> ... "POST /echo" 200 OK` | `client.py` (or **Try it out** in `/docs`) sent a message and got a successful reply. End-to-end test passed. |

Seeing the client's IP in these log lines also confirms which machine is calling the server.

> Before sharing logs, mask IPs, usernames and hostnames as above. Also strip any tracking query strings (e.g. `?utm_source=...`) that get added when you open a link copied from a chat or web page; they're harmless to the server, but they're noise in docs.

### 1.5 Verify locally on the Jetson
In a second Jetson terminal:
```bash
curl http://localhost:8000/health
# {"status":"online","device":"Jetson Orin Nano"}

curl -X POST http://localhost:8000/echo \
     -H "Content-Type: application/json" \
     -d '{"message":"Hello Jetson!"}'
```
If these fail, fix the server before touching the client (see [troubleshooting](troubleshooting.md)).

### 1.6 Allow port 8000 through the firewall (only if one is active)
```bash
sudo ufw status
# If it says "active":
sudo ufw allow from 192.168.0.0/16 to any port 8000 proto tcp
```
Adjust the subnet to your own LAN. Open the single port instead of disabling the firewall.

## 2. Alienware — run the client (Windows PowerShell)

### 2.1 Set up the environment
Copy the `alienware/` folder to your Windows project directory (for example `C:\ai-lab`), then:

```powershell
cd C:\ai-lab
python -m venv venv                         # skip if venv\ already exists
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt   # installs requests
```
If PowerShell blocks `Activate.ps1`, skip activation and call `.\venv\Scripts\python.exe` directly in the following steps.

### 2.2 Check network reachability
```powershell
Test-NetConnection <JETSON_IP> -Port 8000
```
Expect `TcpTestSucceeded : True`. If it is `False`, check that the server is running, the IP is correct, and the firewall allows port 8000.

### 2.3 Test in the browser (optional)
- `http://<JETSON_IP>:8000/health` → expect `{"status":"online", ...}`
- `http://<JETSON_IP>:8000/docs` → expand **POST /echo**, choose **Try it out**, enter `{"message":"Hello Jetson!"}` and click **Execute**. Expect response code 200.

Or from PowerShell (use `curl.exe`, not the `curl` alias):
```powershell
curl.exe http://<JETSON_IP>:8000/health
```

### 2.4 Run the client
`client.py` reads the Jetson address from the `JETSON_IP` environment variable; it does not hardcode one.

```powershell
$env:JETSON_IP = '<JETSON_IP>'   # current session only
python client.py
```
To keep the value across new PowerShell windows, run `setx JETSON_IP "<JETSON_IP>"` once and open a new terminal.

Expected output (illustrative):
```
HTTP status: 200
Response body: {"device":"Jetson Orin Nano","received_message":"Hello Jetson, this is my Alienware!","response":"Hello Alienware! Message received successfully."}
Device: Jetson Orin Nano
Message received: Hello Jetson, this is my Alienware!
Response: Hello Alienware! Message received successfully.
```
If `JETSON_IP` is not set, the client prints a reminder and exits without sending a request.

## 3. Shut down
- Stop the server on the Jetson with **Ctrl+C**.
- Run `deactivate` in each terminal to leave the virtual environment.

## Quick checklist
- [ ] `hostname -I` on Jetson gives `<JETSON_IP>`
- [ ] Server running with `--host 0.0.0.0 --port 8000`
- [ ] `curl localhost:8000/health` works on Jetson
- [ ] `Test-NetConnection <JETSON_IP> -Port 8000` succeeds on Alienware
- [ ] `$env:JETSON_IP` set, and `python client.py` prints `HTTP status: 200`

Tip: if the Jetson's IP changes after reboots, add a DHCP reservation for it on your router.
