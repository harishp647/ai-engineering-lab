# Troubleshooting

| Symptom | Check / fix |
|---|---|
| Connection refused / WinError 10061 | Start Uvicorn on Jetson; verify IP and port. |
| 404 Not Found | Running server lacks /system-info; check actual main.py and restart. |
| Swagger missing endpoint | Check /openapi.json; refresh Ctrl+F5. |
| Address already in use | Stop old Project 1 server; do not run both on 8000. |
| No module named psutil | Activate correct environment; python -m pip install -r requirements.txt. |
| GPU or temperature null | Run tegrastats manually; check executable and output format. |
| Request timeout | Check network and server logs; sampling takes several seconds. |
| nano not found | Use vi, install nano, or deploy via git pull. |
| Git authentication failure | Private repo requires authorized SSH or token/credential manager, not account password. |

Jetson commands: pwd; python -c "import main; print(main.__file__)"; python -c "from main import app; print([r.path for r in app.routes])"; ss -ltnp | grep :8000; hostname -I.
Alienware PowerShell: Test-NetConnection 192.168.1.170 -Port 8000.
Updating a file on Alienware does not update Jetson. Commit and push, then pull on Jetson and restart. Never overwrite uncommitted changes blindly. No firewall changes are required if connectivity already works.
