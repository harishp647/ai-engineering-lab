# Revision notes
- RAG = retrieve relevant external evidence, augment prompt, generate answer.
- Embeddings represent semantic similarity; they are not generated answers.
- Chunking balances retrieval granularity and context; overlap reduces boundary loss.
- Exact cosine search is sufficient for this small lab; persistent vector DB and approximate nearest neighbor search are later extensions.
- Retrieval and generation are separate models and stages.
- RAG is not fine-tuning: model weights are unchanged.
- Evaluate retrieval relevance, grounded answer correctness, abstention and latency.
- Limits: one English text PDF, 10 MiB, 100 pages, 2000 chunks, in-memory index, trusted inputs, no authentication, no OCR, no guaranteed citation accuracy.
- Next: agent tools, persistent retrieval, stronger evaluation and access controls.
