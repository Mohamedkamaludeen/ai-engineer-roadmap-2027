"""Generate the datasets and expected results of projects 01 to 04, 06 and 12.

The other projects contain hand-written data (07 to 11) or create it themselves (05).

Everything is synthetic and deterministic, so the files can be recreated at any time:

    python tools/make_project_assets.py

Needs numpy, pandas and scikit-learn. Learners do not need to run this file.
"""
from __future__ import annotations

import csv
import io
import json
import random
import subprocess
import sys
from datetime import date, timedelta
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
PROJECTS = ROOT / "projects"
KEYS = ROOT / "assessments" / "answer-keys" / "projects"


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def write_json(path: Path, data) -> None:
    write(path, json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def write_jsonl(path: Path, rows) -> None:
    write(path, "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))


def write_frame(path: Path, frame: pd.DataFrame) -> None:
    write(path, frame.to_csv(index=False, lineterminator="\n"))


# --------------------------------------------------------------------------
def project_01():
    rng = random.Random(11)
    shops = {
        "groceries": ["Corner Market", "Green Basket", "Daily Foods"], "transport": ["City Metro", "Fuel Stop", "Ride Share"],
        "software": ["Cloud Hosting", "Design Tool", "Code Editor"], "dining": ["Noodle House", "Cafe Aurora"],
        "utilities": ["Power Company", "Fibre Internet"], "travel": ["Skyline Air", "Harbour Hotel"],
    }
    span = {"groceries": (12, 95), "transport": (3, 60), "software": (9, 140), "dining": (8, 70), "utilities": (35, 120), "travel": (90, 1400)}
    weights = {"groceries": 8, "transport": 6, "software": 3, "dining": 5, "utilities": 2, "travel": 1}
    rows, day = [], date(2027, 1, 2)
    for n in range(1, 81):
        category = rng.choices(list(weights), list(weights.values()))[0]
        low, high = span[category]
        amount = rng.randint(low * 100, high * 100) / 100
        text = f"{amount:,.2f}" if rng.random() < 0.5 else f"{amount:.2f}"
        name = category.title() if rng.random() < 0.3 else category
        rows.append([f"E{n:03d}", day.isoformat(), rng.choice(shops[category]), f" {name} " if rng.random() < 0.1 else name, text])
        day += timedelta(days=rng.choice([0, 1, 1, 2]))
    rows[14][3] = ""
    rows[33][3] = "   "
    bad = [
        (6, ["E900", "2027-01-09", "Receipt lost", "groceries", ""]),
        (13, ["E004", "2027-01-14", "Booked twice", "transport", "12.00"]),
        (21, ["E901", "2027-02-30", "Impossible day", "dining", "20.00"]),
        (29, ["E902", "2027-02-11", "Text amount", "software", "twelve"]),
        (38, ["", "2027-02-20", "No identifier", "dining", "18.40"]),
        (47, ["E903", "2027-03-01", "Refund booked here", "travel", "-250.00"]),
        (55, ["E904", "2027-03-07", "Zero value", "utilities", "0"]),
        (63, ["E905", "03/15/2027", "Other date format", "transport", "7.80"]),
        (70, ["E906", "2027-03-20", "Not a number", "software", "NaN"]),
    ]
    for position, row in sorted(bad, reverse=True):
        rows.insert(position, row)
    base = PROJECTS / "01-python-expense-analyzer"
    header = ["id", "date", "description", "category", "amount"]

    def save(name, body):
        buffer = io.StringIO()
        csv.writer(buffer, lineterminator="\n").writerows([header, *body])
        write(base / "data" / name, buffer.getvalue())

    save("expenses.csv", rows)
    save("expenses_empty.csv", [])
    save("expenses_small.csv", [
        ["S1", "2027-04-01", "Tea, two cups", "dining", "10.005"], ["S2", "2027-04-30", "Tram", "Transport", "10.005"],
        ["S3", "2027-05-01", "Laptop", "software", "1,299.99"], ["S3", "2027-05-02", "Laptop again", "software", "1,299.99"],
    ])
    for source, folder in (("expenses.csv", "main"), ("expenses_small.csv", "small"), ("expenses_empty.csv", "empty")):
        subprocess.run([sys.executable, str(KEYS / "01_expense_analyzer.py"), str(base / "data" / source), "--out", str(base / "expected" / folder)],
                       check=True, stdout=subprocess.DEVNULL)


# --------------------------------------------------------------------------
def project_02():
    rng = np.random.default_rng(22)
    n = 3000
    start = pd.Timestamp("2027-01-01")
    hours = rng.choice(np.arange(10, 23), n, p=np.array([2, 4, 9, 8, 3, 2, 3, 6, 12, 13, 9, 5, 2]) / 78)
    when = start + pd.to_timedelta(rng.integers(0, 90, n), "D") + pd.to_timedelta(hours, "h") + pd.to_timedelta(rng.integers(0, 60, n), "min")
    city = rng.choice(["Colombo", "Kandy", "Galle"], n, p=[0.55, 0.28, 0.17])
    distance = np.round(rng.gamma(2.2, 1.5, n) + 0.4, 1)
    weather = rng.choice(["clear", "cloudy", "rain"], n, p=[0.5, 0.28, 0.22])
    peak = np.isin(hours, [12, 13, 18, 19, 20])
    minutes = 12 + 3.1 * distance + 6 * peak + 7 * (weather == "rain") + np.select([city == "Kandy", city == "Galle"], [6, -2], 0)
    minutes = np.maximum(6, np.round(minutes * rng.lognormal(0, 0.22, n))).astype(int)
    rating = np.clip(np.round(5.1 - 0.035 * np.maximum(minutes - 25, 0) + rng.normal(0, 0.5, n)), 1, 5)
    rating = np.where(rng.random(n) < np.where(minutes > 45, 0.55, 0.18), np.nan, rating)
    frame = pd.DataFrame({
        "order_id": [f"D{i:05d}" for i in range(n)], "ordered_at": when.strftime("%Y-%m-%d %H:%M"), "city": city, "courier_id": [f"{x:03d}" for x in rng.integers(1, 120, n)],
        "distance_km": distance, "weather": weather, "minutes": minutes, "rating": rating,
    })
    frame.loc[rng.choice(n, 45, replace=False), "distance_km"] = np.nan
    metres = rng.choice(frame.index[frame["distance_km"].notna()], 24, replace=False)
    frame.loc[metres, "distance_km"] = (frame.loc[metres, "distance_km"] * 1000).round()
    frame.loc[rng.choice(n, 9, replace=False), "minutes"] = -1
    odd = rng.choice(n, 60, replace=False)
    frame.loc[odd[:30], "city"] = frame.loc[odd[:30], "city"].str.upper()
    frame.loc[odd[30:], "city"] = frame.loc[odd[30:], "city"] + " "
    frame = pd.concat([frame, frame.sample(37, random_state=1)]).sample(frac=1, random_state=2)
    base = PROJECTS / "02-data-analysis"
    write_frame(base / "data" / "deliveries.csv", frame)
    (base / "expected").mkdir(parents=True, exist_ok=True)
    subprocess.run([sys.executable, str(KEYS / "02_delivery_analysis.py"), str(base / "data" / "deliveries.csv"), str(base / "expected" / "findings.json")],
                   check=True, stdout=subprocess.DEVNULL)


# --------------------------------------------------------------------------
def project_03():
    from sklearn.compose import ColumnTransformer
    from sklearn.ensemble import HistGradientBoostingRegressor
    from sklearn.linear_model import Ridge
    from sklearn.metrics import mean_absolute_error
    from sklearn.pipeline import make_pipeline
    from sklearn.impute import SimpleImputer
    from sklearn.preprocessing import OneHotEncoder, StandardScaler

    rng = np.random.default_rng(33)
    n = 5200
    cities = {"Northport": 14.0, "Eastvale": 11.0, "Southgate": 9.0, "Westbrook": 12.5}
    city = rng.choice(list(cities), n, p=[0.35, 0.25, 0.2, 0.2])
    area = np.round(rng.gamma(6, 11, n) + 18, 0)
    rooms = np.clip(np.round(area / 27 + rng.normal(0, 0.6, n)), 1, 7).astype(int)
    built = rng.integers(1900, 2026, n)
    distance = np.round(rng.gamma(2, 2.4, n), 1)
    balcony = rng.random(n) < 0.45
    floor = rng.integers(0, 12, n)
    day = np.sort(rng.integers(0, 1200, n))
    base_price = np.vectorize(cities.get)(city)
    rent = area * base_price * (1 + 0.0035 * (built - 1970) * (built > 1970) / 2) * np.exp(-0.035 * distance) * (1 + 0.06 * balcony) * (1 + 0.00013 * day)
    rent = np.round(rent * rng.lognormal(0, 0.09, n) + 60, 0)
    frame = pd.DataFrame({
        "id": [f"R{i:05d}" for i in range(n)], "listed_on": [(date(2023, 6, 1) + timedelta(days=int(d))).isoformat() for d in day], "city": city,
        "area_m2": area, "rooms": rooms, "floor": floor, "year_built": built.astype(float), "distance_center_km": distance, "has_balcony": balcony.astype(int), "monthly_rent": rent,
    })
    frame.loc[rng.random(n) < 0.07, "year_built"] = np.nan
    train, test = frame.iloc[:4200], frame.iloc[4200:]
    base = PROJECTS / "03-ml-prediction-api"
    write_frame(base / "data" / "train.csv", train)
    write_frame(base / "data" / "test_features.csv", test.drop(columns="monthly_rent"))
    write_frame(base / "validation" / "test_labels.csv", test[["id", "monthly_rent"]])
    y = test["monthly_rent"]
    features = ["city", "area_m2", "rooms", "floor", "year_built", "distance_center_km", "has_balcony", "days"]
    days = lambda f: f.assign(days=(pd.to_datetime(f["listed_on"]) - pd.Timestamp("2023-06-01")).dt.days)
    prepare = ColumnTransformer([("c", OneHotEncoder(handle_unknown="ignore", sparse_output=False), ["city"])],
                                remainder=make_pipeline(SimpleImputer(strategy="median"), StandardScaler()))
    results = {"median per city": mean_absolute_error(y, test["city"].map(train.groupby("city")["monthly_rent"].median()))}
    rate = (train["monthly_rent"] / train["area_m2"]).groupby(train["city"]).median()
    results["median rent per m2 and city, times area"] = mean_absolute_error(y, test["city"].map(rate) * test["area_m2"])
    for name, model in (("ridge regression", Ridge()), ("histogram gradient boosting", HistGradientBoostingRegressor(random_state=0))):
        fitted = make_pipeline(prepare, model).fit(days(train)[features], train["monthly_rent"])
        results[name] = mean_absolute_error(y, fitted.predict(days(test)[features]))
    write_json(base / "expected" / "reference_results.json", {
        "metric": "mean absolute error on validation/test_labels.csv (lower is better)",
        "measured": {k: round(float(v), 1) for k, v in results.items()},
        "pass_if_mae_at_most": round(float(results["histogram gradient boosting"]) * 1.25, 0),
        "must_beat": "median rent per m2 and city, times area",
    })


# --------------------------------------------------------------------------
def project_04():
    from sklearn.ensemble import HistGradientBoostingClassifier
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import roc_auc_score
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler

    rng = np.random.default_rng(44)

    def month(n, index):
        tenure = rng.integers(1, 72, n)
        plan = rng.choice(["basic", "plus", "pro"], n, p=[0.5, 0.35, 0.15])
        logins = rng.poisson(np.where(plan == "basic", 7, 12), n)
        trend = np.round(rng.normal(-0.02, 0.35, n), 2)
        tickets = rng.poisson(0.5, n)
        late = rng.binomial(3, 0.08, n)
        seats = np.clip(rng.poisson(3, n), 1, 40)
        score = -2.35 - 0.022 * tenure - 0.07 * logins - 1.7 * trend + 0.42 * tickets + 0.75 * late + 0.35 * (plan == "basic") + 0.04 * index + rng.normal(0, 0.45, n) + 0.9
        churn = rng.random(n) < 1 / (1 + np.exp(-score))
        return pd.DataFrame({
            "snapshot_month": f"2026-{index:02d}", "tenure_months": tenure, "plan": plan, "logins_30d": logins, "usage_trend": trend, "tickets_90d": tickets,
            "late_payments_6m": late, "seats": seats, "cancellation_call_minutes": np.where(churn & (rng.random(n) < 0.85), rng.integers(3, 25, n), 0),
            "exit_survey_sent": (churn & (rng.random(n) < 0.9)).astype(int), "churned_next_month": churn.astype(int),
        })

    train = pd.concat([month(1300, m) for m in range(1, 8)], ignore_index=True)
    test = pd.concat([month(1500, m) for m in range(9, 11)], ignore_index=True)
    train.insert(0, "customer_id", [f"C{i:05d}" for i in range(len(train))])
    test.insert(0, "customer_id", [f"T{i:05d}" for i in range(len(test))])
    base = PROJECTS / "04-customer-churn"
    write_frame(base / "data" / "customers_train.csv", train)
    blind = test.drop(columns="churned_next_month").assign(cancellation_call_minutes=0, exit_survey_sent=0)
    write_frame(base / "data" / "customers_test.csv", blind)
    write_frame(base / "validation" / "test_labels.csv", test[["customer_id", "churned_next_month"]])
    honest = ["tenure_months", "logins_30d", "usage_trend", "tickets_90d", "late_payments_6m", "seats"]
    leaky = honest + ["cancellation_call_minutes", "exit_survey_sent"]
    X = lambda f, cols: f[cols].assign(**{p: (f["plan"] == p).astype(int) for p in ("plus", "pro")})
    y, target = test["churned_next_month"].to_numpy(), train["churned_next_month"]

    def report(scores):
        order = np.argsort(-scores, kind="stable")[:300]
        hits = int(y[order].sum())
        return {"auc": round(float(roc_auc_score(y, scores)), 3), "churners_in_top_300": hits, "campaign_value": round(hits * 0.3 * 240 - 300 * 8, 0)}

    results = {"random order": report(rng.random(len(y))), "rule: fewest logins first": report(-test["logins_30d"].to_numpy().astype(float))}
    models = {"logistic regression": make_pipeline(StandardScaler(), LogisticRegression()), "gradient boosting": HistGradientBoostingClassifier(max_depth=3, learning_rate=0.05, random_state=0)}
    for name, model in models.items():
        results[name] = report(model.fit(X(train, honest), target).predict_proba(X(blind, honest))[:, 1])
    trap = HistGradientBoostingClassifier(random_state=0).fit(X(train, leaky), target)
    results["gradient boosting WITH leaking columns"] = report(trap.predict_proba(X(blind, leaky))[:, 1])
    best = results["logistic regression"]
    write_json(base / "expected" / "reference_results.json", {
        "test_customers": len(test), "churn_rate_percent": round(100 * float(y.mean()), 1), "measured": results,
        "pass_if": {"auc_at_least": round(best["auc"] - 0.03, 2), "campaign_value_at_least": round(best["campaign_value"] * 0.85)},
    })


# --------------------------------------------------------------------------
TICKETS = {
    "billing": ["I was charged twice for {p}", "the invoice for {p} shows the wrong amount", "my card was billed after I cancelled {p}", "please send me the receipt for {p}", "why did the price of {p} go up this month", "the discount code was not applied to {p}"],
    "delivery": ["{p} has not arrived yet", "the parcel with {p} was left at the wrong door", "tracking for {p} has not moved for five days", "when will {p} be shipped", "the courier says {p} was delivered but I have nothing", "can I change the delivery address for {p}"],
    "defect": ["{p} stopped working after two days", "{p} makes a loud noise", "the screen of {p} is cracked out of the box", "{p} will not switch on", "the battery of {p} lasts ten minutes", "a part of {p} is broken"],
    "account": ["I cannot log in to my account", "the password reset mail never comes", "please delete my profile", "how do I change my email address", "my account was locked after {p} was ordered", "two factor codes are not accepted"],
    "return": ["I want to send {p} back", "how do I return {p}", "is it possible to exchange {p} for another size", "the return label for {p} does not print", "I changed my mind about {p}", "{p} does not fit and should go back"],
    "product question": ["does {p} work with my phone", "is {p} waterproof", "which cable does {p} need", "what is the difference between {p} and the older model", "can {p} be used outdoors", "how long is the warranty of {p}"],
}
PRODUCTS = ["the headphones", "the desk lamp", "the running shoes", "the coffee grinder", "the backpack", "the tablet", "the smart scale", "the jacket", "the keyboard", "the camera"]
OPENERS = ["", "", "", "hello, ", "hi team, ", "good morning, ", "urgent: ", "second message: "]
CLOSERS = ["", "", "", " please help", " thanks", " this is really annoying", " I need an answer today", " order {o}"]


def ticket(rng, category):
    text = rng.choice(OPENERS) + rng.choice(TICKETS[category]) + rng.choice(CLOSERS)
    if rng.random() < 0.16:
        other = rng.choice([c for c in TICKETS if c != category])
        text += ". also " + rng.choice(TICKETS[other])
    text = text.replace("{p}", rng.choice(PRODUCTS)).replace("{o}", str(rng.randint(10000, 99999)))
    if rng.random() < 0.3:
        i = rng.randrange(1, len(text) - 2)
        text = text[:i] + text[i + 1] + text[i] + text[i + 2:]
    return text


def project_06():
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import f1_score
    from sklearn.pipeline import make_pipeline

    rng = random.Random(66)
    weights = {"billing": 5, "delivery": 6, "defect": 4, "account": 3, "return": 3, "product question": 2}

    def rows(n, prefix, noise):
        out, seen = [], set()
        while len(out) < n:
            label = rng.choices(list(weights), list(weights.values()))[0]
            text = ticket(rng, label)
            if text in seen:
                continue
            seen.add(text)
            if rng.random() < noise:
                label = rng.choice([c for c in weights if c != label])
            out.append({"id": f"{prefix}{len(out):04d}", "text": text, "label": label})
        return out

    train, test = rows(1400, "A", 0.05), rows(400, "B", 0.0)
    base = PROJECTS / "06-nlp-application"
    write_frame(base / "data" / "train.csv", pd.DataFrame(train))
    write_frame(base / "data" / "test_texts.csv", pd.DataFrame(test)[["id", "text"]])
    write_frame(base / "validation" / "test_labels.csv", pd.DataFrame(test)[["id", "label"]])
    X, y = [r["text"] for r in train], [r["label"] for r in train]
    Xt, yt = [r["text"] for r in test], [r["label"] for r in test]
    model = make_pipeline(TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True), LogisticRegression(C=5, max_iter=2000)).fit(X, y)
    score = f1_score(yt, model.predict(Xt), average="macro")
    majority = f1_score(yt, [max(set(y), key=y.count)] * len(yt), average="macro")
    write_json(base / "expected" / "reference_results.json", {
        "metric": "macro F1 on validation/test_labels.csv", "measured": {"always predict the largest class": round(float(majority), 3), "TF-IDF (1-2 grams) + logistic regression": round(float(score), 3)},
        "pass_if_macro_f1_at_least": round(float(score) - 0.03, 2), "note": "About 5% of the training labels are wrong on purpose. The test labels are clean.",
    })


# --------------------------------------------------------------------------
def project_12():
    rng = random.Random(1212)
    problems = {"does not start": "defect", "arrived broken": "defect", "has not arrived": "delivery", "was sent to the wrong address": "delivery", "was charged twice": "billing", "has the wrong price on the invoice": "billing"}
    products = ["TrailPack 30", "BrewMate Mini", "LumaDesk 2", "AeroRun 5", "SoundPod Pro", "FitScale S"]
    starts = ["Hi, my {p} {x}.", "Order {o}: the {p} {x}.", "The {p} that I bought last week {x}.", "Hello team. {p} {x}, order number {o}."]
    moods = {"high": ["I need this solved today.", "This is urgent, we have an event tomorrow.", "Third time I write to you!"], "normal": ["Please check this.", "Could you have a look?", "Thanks for your help."], "low": ["No hurry.", "Whenever you have time.", "Just letting you know."]}
    wishes = {True: ["I want my money back.", "Please refund me.", "I expect a full refund."], False: ["A replacement would be fine.", "How do we continue?", "Can you send a new one?", ""]}

    def example(n):
        product, (phrase, issue) = rng.choice(products), rng.choice(list(problems.items()))
        order = str(rng.randint(100000, 999999))
        start = rng.choice(starts)
        urgency, refund = rng.choice(list(moods)), rng.random() < 0.4
        parts = [start.format(p=product, x=phrase, o=order), rng.choice(moods[urgency]), rng.choice(wishes[refund])]
        answer = {"product": product, "issue": issue, "urgency": urgency, "refund_requested": refund, "order_number": order if "{o}" in start else None}
        return {"id": n, "messages": [
            {"role": "system", "content": "Convert the customer message into JSON with the keys product, issue, urgency, refund_requested and order_number. Use null if the order number is missing. Reply with JSON only."},
            {"role": "user", "content": " ".join(p for p in parts if p)}, {"role": "assistant", "content": json.dumps(answer)}]}

    seen, rows = set(), []
    while len(rows) < 620:
        row = example(f"X{len(rows):04d}")
        if row["messages"][1]["content"] not in seen:
            seen.add(row["messages"][1]["content"])
            rows.append(row)
    base = PROJECTS / "12-fine-tuning"
    write_jsonl(base / "data" / "train.jsonl", rows[:440])
    write_jsonl(base / "data" / "validation.jsonl", rows[440:500])
    write_jsonl(base / "data" / "test_inputs.jsonl", [{**r, "messages": r["messages"][:2]} for r in rows[500:]])
    write_jsonl(base / "validation" / "test_expected.jsonl", [{"id": r["id"], "expected": json.loads(r["messages"][2]["content"])} for r in rows[500:]])


# --------------------------------------------------------------------------
def main():
    for job in (project_01, project_02, project_03, project_04, project_06, project_12):
        job()
        print("done", job.__name__)


if __name__ == "__main__":
    main()
