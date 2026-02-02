from fastapi import FastAPI
from prometheus_client import Counter, generate_latest
from starlette.responses import Response
from prometheus_fastapi_instrumentator import Instrumentator


app = FastAPI()

REQUESTS = Counter("app_v1_requests_total", "Total requests to v1")

@app.get("/")
def home():
    REQUESTS.inc()
    return {"version": "v1", "status": "stable"}

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type="text/plain")

@app.get("/")
def root():
    return {"version": "v1"}

Instrumentator().instrument(app).expose(app)

