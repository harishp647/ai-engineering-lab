import os
import base64
import requests
import streamlit as st

st.set_page_config(page_title="YOLO Object Detection")
st.title("Jetson YOLO Object Detection")
ip = st.sidebar.text_input("Jetson IP", os.getenv("JETSON_IP", "192.168.1.170"))
image = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])
if image:
    st.image(image, caption="Original image")
    if st.button("Detect objects"):
        try:
            with st.spinner("Running inference on Jetson..."):
                response = requests.post(f"http://{ip.strip()}:8001/detect",
                    files={"file": (image.name, image.getvalue(), image.type)}, timeout=120)
                response.raise_for_status()
                data = response.json()
            st.image(base64.b64decode(data["annotated_image_base64"]), caption="Detected objects")
            st.metric("Objects detected", data["count"])
            st.write("Model:", data["model"], "| Device:", data["device"])
            st.write("Inference time (ms):", data["inference_ms"])
            st.dataframe(data["detections"])
        except (requests.RequestException, ValueError, KeyError) as error:
            st.error(f"Detection failed: {error}")
