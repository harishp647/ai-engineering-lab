import asyncio
import traceback
import base64
import hashlib
import streamlit as st
from sentence_transformers import SentenceTransformer
from assistant import run_assistant
from rag import MODEL, extract_chunks, embed_chunks

st.set_page_config(page_title="Distributed AI Assistant", layout="wide")
st.title("Distributed AI Assistant")
st.caption("Local LangGraph + MCP + Jetson. One task per turn; history is display-only.")
ip = st.sidebar.text_input("Jetson IP", "192.168.1.170")
override = st.sidebar.selectbox("Route", ["auto", "monitor", "health", "rag", "vision", "general"])
@st.cache_resource
def encoder():
    return SentenceTransformer(MODEL, device="cpu")

pdf = st.file_uploader("Trusted text PDF", type=["pdf"])
raw = pdf.getvalue() if pdf else None
digest = hashlib.sha256(raw).hexdigest() if raw else None
if st.session_state.get("digest") != digest:
    st.session_state.pop("index", None)
    st.session_state["digest"] = digest
if raw and st.button("Index PDF"):
    try:
        chunks = extract_chunks(raw)
        st.session_state["index"] = {"chunks": chunks, "vectors": embed_chunks(chunks, encoder())}
    except Exception as exc:
        st.error(str(exc))
index = st.session_state.get("index")
if index is not None:
    st.success(f"Indexed {len(index['chunks'])} chunks")
image = st.file_uploader("Image", type=["png", "jpg", "jpeg"])
history = st.session_state.setdefault("history", [])
if st.sidebar.button("Clear history"):
    history.clear()
for item in history:
    with st.chat_message("user"):
        st.text(item["question"])
    with st.chat_message("assistant"):
        result = item["result"]
        if result.get("error"):
            st.error(result["error"])
            if result.get("debug_traceback"):
                with st.expander("Technical error details"):
                    st.code(result["debug_traceback"], language="text")
        else:
            st.text(result.get("answer", ""))
            if result.get("image"):
                st.image(base64.b64decode(result["image"]))
            if result.get("details"):
                st.json(result["details"])
            for hit in result.get("evidence", []):
                with st.expander(f"Page {hit['page']} — similarity {hit['score']:.3f}"):
                    st.text(hit["text"])
        st.caption(f"Latency: {result.get('latency_seconds', 'n/a')} seconds")
        st.write(result.get("trace", []))
question = st.chat_input("Ask a question", max_chars=400)
if question:
    try:
        with st.spinner("Running MCP workflow..."):
            result = asyncio.run(run_assistant(ip, question, override, index, encoder() if index is not None else None, image.getvalue() if image else None))
    except Exception as exc:
        result = {"error": str(exc), "debug_traceback": traceback.format_exc()}
        traceback.print_exc()
    history.append({"question": question, "result": result})
    del history[:-10]
    st.rerun()
