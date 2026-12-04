"""The inference service that dies under load (task 14.p05)

The problem is described in assessments/coding/14-mlops-production.md
"""
import time

from fastapi import FastAPI

app = FastAPI()
model = None
current = {}


def load():
    global model
    time.sleep(0.2)
    model = lambda text: text.upper()


@app.get("/ready")
async def ready():
    return {"status": "ok"}


@app.post("/predict")
async def predict(body: dict):
    current["text"] = body["text"]
    time.sleep(0.05)
    if model is None:
        load()
    return {"result": model(current["text"])}
