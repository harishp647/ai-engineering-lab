import os
import time
import requests
import streamlit as st
from client import generate

st.set_page_config(page_title="Jetson Local LLM")
st.title("Jetson Local LLM")
ip = st.sidebar.text_input("Jetson IP", os.getenv("JETSON_IP", "192.168.1.170"))
max_tokens = st.sidebar.slider("Maximum output tokens", 32, 256, 128)
temperature = st.sidebar.slider("Temperature", 0.0, 1.0, 0.3, 0.1)
st.caption("Independent prompts; no conversation memory yet.")
prompt = st.text_area("Enter your prompt", max_chars=2000)
if st.button("Generate", disabled=not prompt.strip()):
    start = time.perf_counter()
    try:
        with st.spinner("Generating on Jetson..."):
            result = generate(prompt, ip.strip(), max_tokens, temperature)
        st.write(result["answer"])
        st.metric("End-to-end latency (seconds)", round(time.perf_counter()-start, 2))
        st.json(result.get("usage", {}))
        if result.get("finish_reason") == "length":
            st.info("Output token limit reached.")
    except (requests.RequestException, ValueError, KeyError) as error:
        st.error(f"Request failed: {error}")
