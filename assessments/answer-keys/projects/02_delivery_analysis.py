"""Reference solution for Project 02 - Exploratory Data Analysis.

Produces projects/02-data-analysis/expected/findings.json from data/deliveries.csv.
Try the analysis yourself first, then compare your numbers and your cleaning decisions.

Usage:  python 02_delivery_analysis.py deliveries.csv findings.json
"""
from __future__ import annotations

import json
import sys

import pandas as pd


def clean(path: str) -> tuple[pd.DataFrame, dict]:
    raw = pd.read_csv(path, dtype={"order_id": "string", "courier_id": "string"})
    steps = {"rows_raw": len(raw)}
    data = raw.drop_duplicates()
    steps["exact_duplicates_removed"] = steps["rows_raw"] - len(data)
    steps["missing_distance"] = int(data["distance_km"].isna().sum())
    steps["missing_rating"] = int(data["rating"].isna().sum())
    data = data.assign(
        ordered_at=pd.to_datetime(data["ordered_at"]),
        city=data["city"].str.strip().str.title(),
    )
    # A distance above 100 km inside one city is a metre value that was stored as kilometres.
    metres = data["distance_km"] > 100
    steps["distances_converted_from_metres"] = int(metres.sum())
    data.loc[metres, "distance_km"] = data.loc[metres, "distance_km"] / 1000
    impossible = data["minutes"] <= 0
    steps["impossible_durations_removed"] = int(impossible.sum())
    data = data.loc[~impossible]
    steps["rows_clean"] = len(data)
    return data, steps


def analyse(data: pd.DataFrame, steps: dict) -> dict:
    hour = data["ordered_at"].dt.hour
    late = data["minutes"] > 45
    by_city = data.groupby("city")["minutes"].median()
    rain, dry = data["weather"] == "rain", data["weather"] != "rain"
    near = data["distance_km"].between(0, 3)
    peak = hour.isin([12, 13, 18, 19, 20])
    r = lambda value, digits=1: round(float(value), digits)
    return {
        "cleaning": steps,
        "median_minutes": r(data["minutes"].median()),
        "mean_minutes": r(data["minutes"].mean()),
        "p95_minutes": r(data["minutes"].quantile(0.95)),
        "late_share_percent": r(100 * late.mean()),
        "median_minutes_by_city": {c: r(v) for c, v in by_city.sort_index().items()},
        "slowest_city": by_city.idxmax(),
        "median_minutes_rain": r(data.loc[rain, "minutes"].median()),
        "median_minutes_no_rain": r(data.loc[dry, "minutes"].median()),
        "late_share_peak_percent": r(100 * late[peak].mean()),
        "late_share_off_peak_percent": r(100 * late[~peak].mean()),
        "correlation_distance_minutes": r(data["distance_km"].corr(data["minutes"]), 2),
        "share_without_rating_percent": r(100 * data["rating"].isna().mean()),
        "share_without_rating_when_late_percent": r(100 * data.loc[late, "rating"].isna().mean()),
        "short_trips_median_minutes": r(data.loc[near, "minutes"].median()),
    }


if __name__ == "__main__":
    frame, log = clean(sys.argv[1])
    result = analyse(frame, log)
    with open(sys.argv[2], "w", encoding="utf-8", newline="\n") as handle:
        json.dump(result, handle, indent=2)
        handle.write("\n")
    print(json.dumps(result, indent=2))
