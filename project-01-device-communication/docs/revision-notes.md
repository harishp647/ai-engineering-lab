# Quick revision

Remember: client sends, server receives, endpoint routes, JSON carries data.

1. Start Jetson server with Uvicorn on 0.0.0.0:8000.
2. Test GET /health in a browser.
3. Test POST /echo in Swagger /docs.
4. Run client.py on Alienware using the correct Jetson IP.
5. Check HTTP status before reading JSON fields.

## Interview questions
**What is FastAPI?** A Python web framework for building APIs.

**What is Uvicorn?** An ASGI server that runs the FastAPI application.

**Why bind to 0.0.0.0?** To accept connections on network interfaces, rather than only loopback.

**Why not use localhost on Alienware?** Localhost refers to Alienware itself, not Jetson.

**What is HTTP 405?** Method not allowed for the requested resource.

**What is a timeout?** A limit on waiting for network activity; prevents indefinite waits.

**Why use a virtual environment?** To isolate project dependencies.

**How does this relate to AI?** The echo function can later be replaced or supplemented by an inference function; the client-server pattern remains the same.

## Practice without copying
Recreate /health and /echo from memory. Add a GET /version endpoint. Explain the request and response flow aloud. Next project: expose Jetson hardware metrics through /system-info.
