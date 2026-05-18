import os
import time
from fastapi import FastAPI, HTTPException, Response
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST
import psycopg2
from psycopg2.extras import RealDictCursor

app = FastAPI()
REQUESTS = Counter("order_requests_total", "Total order requests")
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@postgres:5432/postgres")


def get_db():
    return psycopg2.connect(DATABASE_URL, cursor_factory=RealDictCursor)


def init_db():
    for _ in range(10):
        try:
            conn = get_db()
            cur = conn.cursor()
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS orders (
                  id serial PRIMARY KEY,
                  item text NOT NULL
                )
                """
            )
            conn.commit()
            cur.close()
            conn.close()
            return
        except Exception:
            time.sleep(1)
    raise RuntimeError("Unable to connect to Postgres")


@app.on_event("startup")
def startup():
    init_db()


@app.get("/")
def read_root():
    REQUESTS.inc()
    return {"service": "order-service", "status": "online"}


@app.get("/orders")
def orders():
    REQUESTS.inc()
    try:
        conn = get_db()
        cur = conn.cursor()
        cur.execute("SELECT id, item FROM orders ORDER BY id")
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return rows
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


@app.post("/orders")
def create_order(item: str = "Product A"):
    REQUESTS.inc()
    try:
        conn = get_db()
        cur = conn.cursor()
        cur.execute("INSERT INTO orders (item) VALUES (%s) RETURNING id, item", (item,))
        order = cur.fetchone()
        conn.commit()
        cur.close()
        conn.close()
        return order
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


@app.get("/health")
def health():
    try:
        conn = get_db()
        cur = conn.cursor()
        cur.execute("SELECT 1")
        cur.close()
        conn.close()
        return {"status": "healthy", "database": "connected"}
    except Exception:
        return {"status": "unhealthy", "database": "disconnected"}


@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)
