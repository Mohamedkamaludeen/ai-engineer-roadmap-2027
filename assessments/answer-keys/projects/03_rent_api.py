"""Reference solution for Project 03 - ML Prediction API (training, prediction file and service).

    python 03_rent_api.py train       data/train.csv model.joblib
    python 03_rent_api.py predict     model.joblib data/test_features.csv predictions.csv
    MODEL_PATH=model.joblib uvicorn 03_rent_api:app        (rename the file first, modules cannot start with a digit)

Needs pandas, scikit-learn, joblib, fastapi and uvicorn.
"""
from __future__ import annotations

import os
import sys
from contextlib import asynccontextmanager
from datetime import date

import joblib
import pandas as pd
from fastapi import Depends, FastAPI, HTTPException, Request
from pydantic import BaseModel, Field
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

NUMERIC = ["area_m2", "rooms", "floor", "year_built", "distance_center_km", "has_balcony", "days"]
EPOCH = pd.Timestamp("2023-06-01")


def features(frame: pd.DataFrame) -> pd.DataFrame:
    """The one function that training and serving share."""
    listed = pd.to_datetime(frame["listed_on"])
    result = frame.assign(days=(listed - EPOCH).dt.days)[["city", *NUMERIC]]
    return result.astype({name: float for name in NUMERIC})


def train(path: str) -> dict:
    data = pd.read_csv(path).sort_values("listed_on")
    cut = int(len(data) * 0.85)
    prepare = ColumnTransformer([("city", OneHotEncoder(handle_unknown="ignore", sparse_output=False), ["city"])], remainder="passthrough")
    model = Pipeline([("prepare", prepare), ("model", HistGradientBoostingRegressor(random_state=0))])
    model.fit(features(data.iloc[:cut]), data["monthly_rent"].iloc[:cut])
    validation = data.iloc[cut:]
    mae = float((model.predict(features(validation)) - validation["monthly_rent"]).abs().mean())
    model.fit(features(data), data["monthly_rent"])
    return {"model": model, "version": f"rent-{date.today():%Y%m%d}", "validation_mae": round(mae, 1), "trained_until": data["listed_on"].iloc[-1]}


class Flat(BaseModel):
    listed_on: date
    city: str = Field(min_length=1, max_length=60)
    area_m2: float = Field(gt=5, le=1000)
    rooms: int = Field(ge=1, le=30)
    floor: int = Field(ge=-2, le=120)
    year_built: int | None = Field(default=None, ge=1700, le=2100)
    distance_center_km: float = Field(ge=0, le=200)
    has_balcony: bool


class Prediction(BaseModel):
    monthly_rent: float
    model_version: str


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.bundle = joblib.load(os.environ.get("MODEL_PATH", "model.joblib"))
    yield


app = FastAPI(title="Rent prediction", lifespan=lifespan)


def bundle(request: Request) -> dict:
    loaded = getattr(request.app.state, "bundle", None)
    if loaded is None:
        raise HTTPException(503, "model is not loaded")
    return loaded


@app.get("/health")
def health(b: dict = Depends(bundle)):
    return {"status": "ok", "model_version": b["version"], "validation_mae": b["validation_mae"]}


@app.post("/predict")
def predict(flat: Flat, b: dict = Depends(bundle)) -> Prediction:
    row = pd.DataFrame([flat.model_dump()])
    return Prediction(monthly_rent=round(float(b["model"].predict(features(row))[0]), 2), model_version=b["version"])


if __name__ == "__main__":
    command, *args = sys.argv[1:] or ["help"]
    if command == "train":
        trained = train(args[0])
        joblib.dump(trained, args[1])
        print({k: v for k, v in trained.items() if k != "model"})
    elif command == "predict":
        loaded, rows = joblib.load(args[0]), pd.read_csv(args[1])
        pd.DataFrame({"id": rows["id"], "monthly_rent": loaded["model"].predict(features(rows)).round(2)}).to_csv(args[2], index=False)
    else:
        raise SystemExit(__doc__)
