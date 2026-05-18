from fastapi import FastAPI, Response
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = FastAPI()
REQUESTS = Counter("auth_requests_total", "Total auth requests")

@app.get("/")
def read_root():
    REQUESTS.inc()
    return {"service": "auth-service", "status": "ok"}

@app.get("/login")
def login():
    REQUESTS.inc()
    return {"status": "login endpoint", "user": "guest"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)
