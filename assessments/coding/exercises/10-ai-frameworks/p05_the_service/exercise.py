"""The service that loads a model per request (task 10.p05)

The problem is described in assessments/coding/10-ai-frameworks.md
"""
import time

from fastapi import FastAPI

app = FastAPI()
LOADS = []


def load_model():
    LOADS.append(time.time())
    time.sleep(0.05)
    return lambda texts: [len(t) % 2 for t in texts]


@app.post("/classify")
async def classify(body: dict):
    model = load_model()
    labels = model(body["texts"])
    return {"labels": labels, "share": sum(labels) / len(labels)}
