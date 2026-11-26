import platform
import psutil

print("Device:", platform.node())
print("Operating System:", platform.system())
print("CPU Usage:", psutil.cpu_percent(interval=1), "%")
print("CPU Cores:", psutil.cpu_count())
print("RAM Usage:", psutil.virtual_memory().percent, "%")
print("Disk Usage:", psutil.disk_usage("/").percent, "%")
