# Simple code explanation

A language model predicts the next token repeatedly. A token is a piece of text, not necessarily a word. The model uses learned weights; it does not look up a database of answers. GGUF stores model tensors and metadata. Q4_K_M is a mixed quantization format that reduces weight storage and memory demand, with possible quality tradeoffs. Runtime RAM also includes context cache and buffers.

llama.cpp is a C/C++ inference engine, not a model. llama-server exposes a local OpenAI-compatible HTTP interface; this does not call OpenAI. CUDA executes offloaded layers on Jetson. -ngl 99 requests all possible layers on GPU; verify actual offload in logs. -c 2048 limits context; -np 1 limits parallel slots.

FastAPI Prompt is like a Java DTO with validation. messages is a list of dictionaries similar to List<Map<String,String>>. system sets instructions, user supplies input. max_tokens caps output; temperature controls sampling randomness. stream=False waits for the complete response. choices[0].message.content extracts generated text. HTTP 503 means model unavailable, 504 timeout, 502 upstream failure.

Alienware requests.post sends JSON, unlike Project 4 multipart image upload. Streamlit shows generated text, usage and total elapsed time. Each request is independent; no conversation history yet.

Dry run: user asks 'What is Java?' -> FastAPI validates -> llama.cpp tokenizes -> neural network predicts tokens repeatedly -> text decoded -> JSON -> Streamlit. Outputs can be incorrect; verify facts and code.
