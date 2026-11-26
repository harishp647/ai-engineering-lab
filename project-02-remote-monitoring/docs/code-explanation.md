# Code explanation

## Standalone test
import psutil loads a third-party system utility library; import platform loads Python's standard library. platform.node() gives the hostname. cpu_percent(interval=1) measures CPU activity over one second; cpu_count() returns logical CPU count. virtual_memory() returns a named tuple-like object; memory.percent accesses its field, just like data.message in Project 1. disk_usage("/") measures the filesystem mounted at /.

## GPU function
get_jetson_stats initializes all optional fields to None (Java null). subprocess.Popen launches tegrastats without a shell (similar to Java ProcessBuilder). stdout=PIPE captures output; stderr=DEVNULL discards error output. communicate(timeout=2.5) waits for output; tegrastats normally runs continuously, so TimeoutExpired triggers kill and a second communicate to collect output and reap the process. OSError handles a missing executable. The with block manages process resources. Regex GR3D_FREQ followed by whitespace and digits plus % captures utilization; cpu@ and gpu@ capture temperatures. re.findall returns matches, [-1] selects the latest match. Different JetPack formats may need regex changes.

## API
@app.get("/system-info") resembles @GetMapping in Spring Boot. No request DTO is needed because the client sends no body. The function gathers metrics and returns a dictionary, serialized to JSON by FastAPI. **get_jetson_stats() merges its dictionary into the response (similar to Map.putAll). Dividing bytes by 1024**3 converts to GiB. CPU sampling and subprocess collection are sequential, so the request takes several seconds.

## Client
requests.get(URL, timeout=15) resembles a REST client call in Java. raise_for_status() raises an exception on HTTP errors. response.json() parses JSON into Python objects. data.items() iterates dictionary key/value pairs, like Map.entrySet(). None is printed as Unavailable. The environment variable JETSON_IP allows changing the address without editing source.

## Live monitoring
while True repeats until Ctrl+C. datetime.now() timestamps successful readings; os.system clears the terminal. time.sleep(5) pauses after each attempt. KeyboardInterrupt handles Ctrl+C. The __name__ guard prevents monitor.py from running its standalone code when imported by live_monitor.py.
