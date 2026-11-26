import os
from datetime import datetime
import pandas as pd
import requests
import streamlit as st

st.set_page_config(page_title="Jetson Monitoring", page_icon="📊", layout="wide")
st.title("Jetson Orin Nano — Hardware Monitoring")
ip = st.sidebar.text_input("Jetson IP", os.getenv("JETSON_IP", "192.168.1.170"))
interval = st.sidebar.slider("Refresh interval (seconds)", 5, 60, 10)
auto = st.sidebar.checkbox("Automatic refresh", value=True)
url = f"http://{ip.strip()}:8000/system-info"
if st.session_state.get("source") != url:
    st.session_state.source = url
    st.session_state.history = []
if st.sidebar.button("Clear history"):
    st.session_state.history = []

def fetch_metrics():
    response = requests.get(url, timeout=15)
    response.raise_for_status()
    data = response.json()
    if not isinstance(data, dict) or "cpu_usage_percent" not in data:
        raise ValueError("Unexpected API response")
    return data

def metric_value(value, unit=""):
    return "Unavailable" if value is None else f"{value:.2f}{unit}"

@st.fragment(run_every=interval if auto else None)
def dashboard():
    st.button("Refresh now")
    try:
        data = fetch_metrics()
    except (requests.RequestException, ValueError) as error:
        st.error(f"Cannot retrieve Jetson metrics: {error}")
        st.info("Check Jetson IP, network and Uvicorn server.")
        return
    now = datetime.now()
    st.success(f"{data.get('device', 'Jetson')} — Connected")
    st.caption(f"Last successful sample: {now:%Y-%m-%d %H:%M:%S}")
    fields = [
        ("CPU usage", "cpu_usage_percent", "%"),
        ("GPU usage", "gpu_usage_percent", "%"),
        ("RAM usage", "ram_usage_percent", "%"),
        ("Disk usage", "disk_usage_percent", "%"),
        ("CPU temperature", "cpu_temperature_c", " °C"),
        ("GPU temperature", "gpu_temperature_c", " °C"),
        ("RAM used", "ram_used_gib", " GiB"),
        ("RAM total", "ram_total_gib", " GiB"),
    ]
    for start in (0, 4):
        for col, (label, key, unit) in zip(st.columns(4), fields[start:start+4]):
            col.metric(label, metric_value(data.get(key), unit))
    st.caption(f"Logical CPU count: {data.get('cpu_cores', 'Unavailable')}")
    ram = data.get("ram_usage_percent")
    if ram is not None and ram >= 80:
        st.warning("RAM utilization is high. Check available memory with free -h before loading AI models.")
    st.session_state.history.append({"time": now, **{key: data.get(key) for _, key, _ in fields}})
    st.session_state.history = st.session_state.history[-120:]
    frame = pd.DataFrame(st.session_state.history).set_index("time")
    st.subheader("Utilization history (%)")
    st.line_chart(frame[["cpu_usage_percent", "gpu_usage_percent", "ram_usage_percent", "disk_usage_percent"]].apply(pd.to_numeric, errors="coerce"))
    st.subheader("Temperature history (°C)")
    st.line_chart(frame[["cpu_temperature_c", "gpu_temperature_c"]].apply(pd.to_numeric, errors="coerce"))
    with st.expander("Raw API response"):
        st.json(data)
    st.caption("History is limited to 120 successful samples per browser session.")

dashboard()
