from fastapi import FastAPI, HTTPException
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST
from starlette.responses import Response
import random

app = FastAPI()

# Canary failure counter
canary_failures = Counter(
    "canary_failures_total",
    "Total number of canary failures"
)

@app.get("/")
def root():
    if random.random() < 0.6:  # 60% failure
        canary_failures.inc()   # 🔥 THIS WAS MISSING
        raise HTTPException(status_code=500, detail="Internal Server Error")
    return {"version": "v2"}

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)
