import hashlib
import os
import time
import streamlit as st
from sentence_transformers import SentenceTransformer
from rag import MODEL, extract_chunks, embed_chunks, retrieve, build_prompt, ask_jetson

st.set_page_config(page_title="Jetson PDF RAG")
st.title("Jetson PDF RAG")
st.caption("Local embeddings on Alienware; generation on Jetson. Text PDFs only.")
ip = st.sidebar.text_input("Jetson IP", os.getenv("JETSON_IP", "192.168.1.170"))
top_k = st.sidebar.slider("Retrieved chunks", 1, 3, 3)

@st.cache_resource
def load_encoder():
    return SentenceTransformer(MODEL, device="cpu")

uploaded = st.file_uploader("Upload a trusted PDF", type=["pdf"])
if uploaded is None:
    st.session_state.pop("index", None)
    st.stop()
raw = uploaded.getvalue()
digest = hashlib.sha256(raw).hexdigest()
if st.session_state.get("index", {}).get("digest") != digest:
    st.session_state.pop("index", None)
if st.button("Build document index"):
    try:
        with st.spinner("Extracting text and embedding chunks..."):
            chunks = extract_chunks(raw)
            vectors = embed_chunks(chunks, load_encoder())
            st.session_state["index"] = dict(digest=digest, chunks=chunks, vectors=vectors)
    except Exception as error:
        st.error(f"Indexing failed: {error}")
index = st.session_state.get("index")
if not index:
    st.info("Build the index before asking questions.")
    st.stop()
st.success(f"Indexed {len(index['chunks'])} chunks")
question = st.text_input("Ask about this document", max_chars=400)
if st.button("Ask", disabled=not question.strip()):
    try:
        start = time.perf_counter()
        with st.spinner("Retrieving evidence and generating on Jetson..."):
            hits = retrieve(question, index["chunks"], index["vectors"], load_encoder(), top_k)
            prompt, used = build_prompt(question, hits)
            result = ask_jetson(ip.strip(), prompt)
        st.write(result["answer"])
        st.metric("Request latency (seconds)", round(time.perf_counter() - start, 2))
        if result.get("finish_reason") == "length":
            st.warning("Output token limit reached")
        st.json(result.get("usage", {}))
        st.subheader("Evidence sent to the model")
        for hit in used:
            with st.expander(f"Page {hit['page']} | cosine similarity {hit['score']:.3f}"):
                st.write(hit["text"])
        st.caption("Similarity is not confidence. Verify answers and citations against evidence.")
    except Exception as error:
        st.error(f"Request failed: {error}")
