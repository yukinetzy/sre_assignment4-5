from fastapi import FastAPI, Response, WebSocket
from prometheus_client import Counter, Gauge, Histogram, generate_latest, CONTENT_TYPE_LATEST
import time
import asyncio

app = FastAPI()

# Metrics
REQUESTS = Counter("chat_requests_total", "Total chat requests")
ACTIVE_CONNECTIONS = Gauge("chat_active_connections", "Active WebSocket connections")
MESSAGE_LATENCY = Histogram("chat_message_latency_seconds", "Message processing latency")
MESSAGES_SENT = Counter("chat_messages_sent_total", "Total messages sent")
ERRORS = Counter("chat_errors_total", "Total errors", ["error_type"])

active_connections = []

@app.get("/")
def read_root():
    REQUESTS.inc()
    return {"service": "chat-service", "status": "ok"}

@app.get("/chat")
def get_chat():
    REQUESTS.inc()
    return {
        "messages": [
            {"id": 1, "user": "Alice", "text": "Hello"},
            {"id": 2, "user": "Bob", "text": "Hi there"}
        ]
    }

@app.post("/chat")
def send_message(user: str = "guest", text: str = ""):
    REQUESTS.inc()
    start = time.time()
    try:
        MESSAGES_SENT.inc()
        MESSAGE_LATENCY.observe(time.time() - start)
        return {"status": "sent", "user": user, "text": text}
    except Exception as e:
        ERRORS.labels(error_type="send_error").inc()
        return {"status": "error", "message": str(e)}

@app.get("/health")
def health():
    return {"status": "healthy", "connections": len(active_connections)}

@app.get("/metrics")
def metrics():
    ACTIVE_CONNECTIONS.set(len(active_connections))
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)

@app.websocket("/ws/chat")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    active_connections.append(websocket)
    ACTIVE_CONNECTIONS.set(len(active_connections))
    
    try:
        while True:
            data = await websocket.receive_text()
            MESSAGES_SENT.inc()
            await websocket.send_text(f"Echo: {data}")
    except Exception as e:
        ERRORS.labels(error_type="websocket_error").inc()
    finally:
        active_connections.remove(websocket)
        ACTIVE_CONNECTIONS.set(len(active_connections))
