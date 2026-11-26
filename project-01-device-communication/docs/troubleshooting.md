# Troubleshooting actual issues

| Symptom | Likely cause | Fix |
|---|---|---|
| WinError 10060 / ConnectTimeout | Client used a stale IP instead of the Jetson's current `<JETSON_IP>` | Check hostname -I on Jetson, update JETSON_IP, test port 8000 |
| HTTP 405 | Server does not allow POST at the requested route | Verify POST /echo in /docs, check decorator and restart server |
| KeyError: device | Error JSON lacked expected device field | Print response, call raise_for_status before reading fields |
| ls not recognized | Windows Command Prompt rather than PowerShell | Use dir in CMD |
| http: not recognized | URL typed as a shell command | Open in browser or use curl.exe |
| source not recognized | Linux activation command used in Windows PowerShell | Use .\venv\Scripts\Activate.ps1 on Windows; source venv/bin/activate on Linux |

If PowerShell blocks activation, use the venv interpreter directly (.\venv\Scripts\python.exe client.py) rather than changing system-wide security settings. If connection fails, verify same LAN, server running, actual IP and firewall rules. Do not disable the firewall wholesale. If port 8000 is already in use, stop the previous server before restarting. If the IP changes frequently, consider a router DHCP reservation.

## Reading the server log
| Log line | Meaning | Action |
|---|---|---|
| `"GET /favicon.ico" 404 Not Found` | Browser requested a tab icon the API doesn't serve | None — harmless |
| `"GET /health?utm_source=..." 200 OK` | URL was opened from a copied link with a tracking parameter | None — FastAPI ignores unknown query params |
| No log line appears when the client runs | Request never reached the server | Wrong `<JETSON_IP>` (e.g. the Docker `172.17.x.x` address), firewall, or different network |
| `"POST /echo" 422 Unprocessable Entity` | Body missing a string `message` field | Send `{"message": "..."}` as JSON |
