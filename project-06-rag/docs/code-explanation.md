# Code explanation
1. PdfReader reads pages, like a Java document parser. Each chunk is a dictionary (similar to Map<String,Object>) with text and page number.
2. Overlap repeats 75 characters between adjacent 450-character chunks to preserve boundary context. This is character-based, not token-based.
3. SentenceTransformer converts text into 384-dimensional numerical vectors. The pretrained embedding model runs on Alienware CPU, not Jetson.
4. normalize_embeddings makes vector length one. vectors @ query computes dot products, equivalent to cosine similarity here. argsort sorts scores and selects top k, like sorting a Java list by score descending.
5. build_prompt adds retrieved passages and page labels while respecting Project 5's 2000-character limit. It skips chunks that do not fit.
6. ask_jetson is a REST client, like Spring RestClient. The existing gateway calls llama.cpp; no model retraining happens.
7. Streamlit session_state stores the index for this browser session; a SHA-256 digest invalidates it when the PDF changes. cache_resource avoids loading the embedding model on every rerun.
8. Retrieved passages are displayed separately so users can check model claims. RAG reduces but does not eliminate hallucinations or prompt injection.
