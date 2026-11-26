"""
Jetson server: a tiny web API that the Alienware talks to.

Run it with:
    python -m uvicorn main:app --host 0.0.0.0 --port 8000

Endpoints:
    GET  /health -> "Are you there?"     replies with the server status
    POST /echo   -> "Here is a message"  replies with the message and a greeting
"""

from fastapi import FastAPI        # The web framework that handles HTTP requests
from pydantic import BaseModel     # Checks that incoming JSON has the right shape

# Create the web app. Uvicorn finds it by the name "app" (main:app).
app = FastAPI()


class EchoRequest(BaseModel):
    """What the client must send to /echo, e.g. {"message": "Hello"}.

    If "message" is missing or not text, FastAPI rejects the request
    automatically with a 422 error, so we never get bad data.
    """
    message: str


@app.get('/health')
def health():
    """Quick check that the server is running. Open it in a browser to test."""
    return {'status': 'online', 'device': 'Jetson Orin Nano'}


@app.post('/echo')
def echo(data: EchoRequest):
    """Receive a message from the client and send back a reply.

    FastAPI has already turned the JSON body into `data`,
    so the text is available as `data.message`.
    """
    # Returning a dict is enough; FastAPI converts it to JSON for us.
    return {
        'device': 'Jetson Orin Nano',
        'received_message': data.message,  # Send the client's message back so it can confirm delivery
        'response': 'Hello Alienware! Message received successfully.'
    }
