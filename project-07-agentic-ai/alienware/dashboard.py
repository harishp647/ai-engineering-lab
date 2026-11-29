import os
import hashlib
import base64
import time
import streamlit as st
from sentence_transformers import SentenceTransformer
from agent import build_agent, TOOLS
from rag import MODEL, extract_chunks, embed_chunks

st.set_page_config(page_title="Jetson Agentic AI")
st.title("Jetson Agentic AI")
st.caption("One model-selected read-only tool per question. No conversation memory.")
ip = st.sidebar.text_input("Jetson IP", os.getenv("JETSON_IP", "192.168.1.170"))
override = st.sidebar.selectbox("Tool selection", ["auto", *TOOLS])

@st.cache_resource
def load_encoder():
    return SentenceTransformer(MODEL, device="cpu")

pdf = st.file_uploader("Optional trusted PDF", type=["pdf"])
if pdf is None:
    st.session_state.pop("index", None)
else:
    raw = pdf.getvalue()
    digest = hashlib.sha256(raw).hexdigest()
    if st.session_state.get("index", {}).get("digest") != digest:
        st.session_state.pop("index", None)
    if st.button("Build PDF index"):
        try:
            with st.spinner("Indexing PDF..."):
                chunks = extract_chunks(raw)
                vectors = embed_chunks(chunks, load_encoder())
                st.session_state["index"] = dict(digest=digest, chunks=chunks, vectors=vectors)
        except Exception as exc:
            st.error(str(exc))
index = st.session_state.get("index")
if index:
    st.success(f"Indexed {len(index['chunks'])} chunks")
image = st.file_uploader("Optional image", type=["jpg", "jpeg", "png"])
question = st.text_input("Ask the agent", max_chars=400)
if st.button("Run agent", disabled=not question.strip()):
    try:
        start = time.perf_counter()
        with st.spinner("Selecting and executing tool..."):
            agent = build_agent(ip.strip(), index, load_encoder() if index else None,
                                image.getvalue() if image else None)
            result = agent.invoke({"question": question, "override": override})
        st.write("Execution trace:", result.get("trace", []))
        st.metric("Latency (seconds)", round(time.perf_counter() - start, 2))
        if result.get("error"):
            st.error(result["error"])
        else:
            st.write(result["answer"])
            if result.get("image"):
                st.image(base64.b64decode(result["image"]))
            if result.get("details"):
                st.json(result["details"])
            for hit in result.get("evidence", []):
                with st.expander(f"Page {hit['page']} | similarity {hit['score']:.3f}"):
                    st.write(hit["text"])
            st.caption("Verify generated claims against tool evidence.")
    except Exception as exc:
        st.error(str(exc))
