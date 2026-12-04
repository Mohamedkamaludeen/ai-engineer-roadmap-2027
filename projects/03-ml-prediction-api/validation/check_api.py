"""Contract test for your running prediction API (standard library only).

Usage:  python validation/check_api.py http://127.0.0.1:8000
"""
import json
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

VALID = {"listed_on": "2026-08-01", "city": "Northport", "area_m2": 70, "rooms": 3, "floor": 2, "year_built": 1998, "distance_center_km": 3.2, "has_balcony": True}


# On Windows "localhost" first tries IPv6, which adds about two seconds per request.
local = lambda url: url.rstrip("/").replace("//localhost", "//127.0.0.1")


def call(base, path, body=None):
    request = urllib.request.Request(base + path, data=None if body is None else json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            return response.status, json.loads(response.read() or b"null")
    except urllib.error.HTTPError as error:
        return error.code, None


def checks(base):
    predict = lambda **change: call(base, "/predict", {**VALID, **change})
    status, body = call(base, "/health")
    yield "GET /health returns 200 and the model version", status == 200 and bool(body.get("model_version"))
    status, first = predict()
    yield "valid request returns 200", status == 200
    yield "response has monthly_rent and model_version", isinstance((first or {}).get("monthly_rent"), (int, float)) and bool(first.get("model_version"))
    rent = (first or {}).get("monthly_rent") or 0
    yield "prediction is plausible (400 to 2500)", 400 < rent < 2500
    yield "same input gives the same output", predict()[1] == first
    bigger = predict(area_m2=110)[1] or {}
    yield "a larger flat costs more", bigger.get("monthly_rent", 0) > rent
    yield "missing year_built is accepted", predict(year_built=None)[0] == 200
    yield "unknown city is accepted or rejected with 422, never 500", predict(city="Atlantis")[0] in (200, 422)
    yield "negative area returns 422", predict(area_m2=-5)[0] == 422
    yield "text instead of a number returns 422", predict(rooms="many")[0] == 422
    yield "missing field returns 422", call(base, "/predict", {"city": "Northport"})[0] == 422
    with ThreadPoolExecutor(20) as pool:
        results = list(pool.map(lambda i: predict(area_m2=30 + i), range(60)))
    yield "60 parallel requests all succeed", all(s == 200 for s, _ in results)
    values = [b["monthly_rent"] for s, b in results if s == 200]
    yield "parallel answers are not mixed up (rent grows with area overall)", bool(values) and values[-1] > values[0]


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    failed = 0
    for name, ok in checks(local(sys.argv[1])):
        print("ok  " if ok else "FAIL", name)
        failed += not ok
    print("\nPASSED" if not failed else f"\n{failed} check(s) failed")
    raise SystemExit(bool(failed))
