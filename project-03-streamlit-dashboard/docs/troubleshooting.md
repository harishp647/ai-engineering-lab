# Troubleshooting

| Symptom | Action |
|---|---|
| No module named streamlit | Use the same venv interpreter for pip and streamlit. |
| st.fragment missing | Install requirements; Streamlit 1.37 or newer is required. |
| Connection refused | Start Project 2 Uvicorn on Jetson. |
| 404 | Check /docs on Jetson; confirm /system-info exists. |
| Timeout | Check IP, LAN and server logs. |
| GPU unavailable | Check tegrastats on Jetson; null is not zero. |
| Empty chart | Wait for more samples; missing readings are not plotted. |
| High RAM warning | Close unnecessary Jetson apps; inspect free -h and top processes. |
| Port 8501 occupied | Add --server.port 8502 to Streamlit command. |
| Dependency install fails | Check Python version and use a supported 3.12/3.13 environment if needed. |

PowerShell: Test-NetConnection 192.168.1.170 -Port 8000; curl.exe http://192.168.1.170:8000/system-info.
Jetson: hostname -I; free -h; ss -ltnp | grep :8000.
Do not expose either service publicly without authentication and network security.
