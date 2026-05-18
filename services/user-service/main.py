from fastapi import FastAPI, Response
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = FastAPI()
REQUESTS = Counter("user_requests_total", "Total user requests")

@app.get("/")
def read_root():
    REQUESTS.inc()
    return {"service": "user-service", "status": "ok"}

@app.get("/profile")
def profile():
    REQUESTS.inc()
    return {"id": 1, "name": "Demo User", "role": "user"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)
