# Revision notes

Training learns weights; inference uses weights. LLM generation is autoregressive: predict next token, append it, repeat until stop or limit. Quantization reduces numerical precision/storage. Context is input plus generated tokens; it is not permanent memory. Temperature changes sampling; max_tokens limits generated length. Prefill processes prompt, decode generates tokens. Tokens/sec differs from end-to-end latency.

Java analogies: Pydantic DTO, FastAPI controller, requests HTTP client, llama.cpp separate inference microservice. Project 4 used image bytes; Project 5 uses text JSON.

Interview questions: What is a token? Why quantize? What is GGUF? Why load model once? Why separate gateway? What is context length? What is temperature? Why can an LLM hallucinate? How is local inference different from cloud APIs?

Verification checklist (pending): CUDA build, model download, GPU offload logs, health, local prompt, remote prompt, Streamlit UI, token usage, latency, monitoring, error recovery. Record exact llama.cpp commit and measured results after testing.
