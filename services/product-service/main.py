from fastapi import FastAPI, Response
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = FastAPI()
REQUESTS = Counter("product_requests_total", "Total product requests")

@app.get("/")
def read_root():
    REQUESTS.inc()
    return {"service": "product-service", "status": "ok"}

@app.get("/products")
def products():
    REQUESTS.inc()
    return [
        {"id": 1, "name": "Product A"},
        {"id": 2, "name": "Product B"}
    ]

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)
