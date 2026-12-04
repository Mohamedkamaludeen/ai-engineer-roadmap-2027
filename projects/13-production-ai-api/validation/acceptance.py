"""Acceptance tests for your production API. Standard library only.

1. Start the mock model:   python validation/mock_model.py --port 9001
2. Start your API and let it use the mock as its model provider.
3. python validation/acceptance.py --api http://127.0.0.1:8000 --mock http://127.0.0.1:9001 --key test-key-1 --other-key test-key-2

The API contract is described in the project README.
"""
import argparse
import json
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

TEXT = "The delivery arrived two days late but the support team solved the problem quickly."


# On Windows "localhost" first tries IPv6, which adds about two seconds per request.
local = lambda url: url.rstrip("/").replace("//localhost", "//127.0.0.1")


def call(url, body=None, key=None, timeout=20):
    headers = {"Content-Type": "application/json", **({"Authorization": f"Bearer {key}"} if key else {})}
    request = urllib.request.Request(url, data=None if body is None else json.dumps(body).encode(), headers=headers)
    started = time.perf_counter()
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            raw, status, head = response.read().decode(), response.status, response.headers
    except urllib.error.HTTPError as error:
        raw, status, head = error.read().decode(), error.code, error.headers
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        data = raw
    return status, data, head, time.perf_counter() - started


def run(api, mock, key, other):
    mode = lambda m, delay=0.2: call(f"{mock}/admin", {"mode": m, "delay": delay})
    analyse = lambda text=TEXT, k=key, **extra: call(f"{api}/v1/analyses", {"text": text, **extra}, k)
    mode("ok")
    yield "GET /health/live returns 200", call(f"{api}/health/live")[0] == 200
    yield "GET /health/ready returns 200", call(f"{api}/health/ready")[0] == 200
    status, data, head, _ = analyse()
    yield "a valid request returns 200", status == 200
    yield "the body has summary, sentiment, model, usage and request_id", isinstance(data, dict) and {"summary", "sentiment", "model", "usage", "request_id"} <= set(data)
    yield "the response has the header X-Request-ID", bool(head.get("X-Request-ID"))
    yield "missing key returns 401", analyse(k=None)[0] == 401
    yield "wrong key returns 401", analyse(k="nope")[0] == 401
    yield "empty text returns 422", analyse(text="")[0] == 422
    yield "a text above 20,000 characters returns 413 or 422", analyse(text="a" * 20_001)[0] in (413, 422)
    before = call(f"{mock}/admin")[1]["calls"]
    unique = f"{TEXT} {time.time()}"
    first, second = analyse(unique)[1], analyse(unique)[1]
    yield "an identical request is answered from the cache", call(f"{mock}/admin")[1]["calls"] == before + 1 and first.get("summary") == second.get("summary")
    analyse(unique, other)
    yield "the cache is not shared between customers", call(f"{mock}/admin")[1]["calls"] == before + 2
    mode("ok", 0.5)
    started = time.perf_counter()
    with ThreadPoolExecutor(10) as pool:
        codes = [r[0] for r in pool.map(lambda i: analyse(f"{TEXT} number {i} {started}", other), range(10))]
    elapsed = time.perf_counter() - started
    yield f"10 parallel requests take under 2.5 s ({elapsed:.1f} s)", codes.count(200) == 10 and elapsed < 2.5
    mode("slow")
    status, data, _, seconds = analyse(f"slow {started}", other)
    yield f"a hanging model leads to 503 or 504 within 10 s ({seconds:.1f} s)", status in (503, 504) and seconds < 10
    mode("down")
    status, data, _, _ = analyse(f"down {started}", other)
    yield "model errors return 502 or 503 with a clear error object", status in (502, 503) and isinstance(data, dict) and "error" in data
    yield "no internal details in the error", "Traceback" not in json.dumps(data) and "9001" not in json.dumps(data)
    mode("garbage")
    yield "invalid model output is not passed on as a success", analyse(f"garbage {started}", other)[0] in (502, 503)
    mode("ok", 0.01)
    time.sleep(6)
    yield "the service recovers after the problem", any(analyse(f"again {i} {started}", other)[0] == 200 or time.sleep(2) for i in range(8))
    with ThreadPoolExecutor(20) as pool:
        codes = [r[0] for r in pool.map(lambda i: analyse(f"flood {i} {started}"), range(90))]
    yield f"90 requests in a burst trigger the limit of 60 per minute (429: {codes.count(429)})", codes.count(429) >= 15
    yield "the limit of one customer does not affect another", analyse(f"other {started}", other)[0] == 200
    status, metrics, _, _ = call(f"{api}/metrics")
    yield "GET /metrics shows requests, latency and tokens", status == 200 and all(w in str(metrics) for w in ("request", "latency", "token"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for name in ("--api", "--mock", "--key", "--other-key"):
        parser.add_argument(name, required=True)
    a = parser.parse_args()
    failed = 0
    for title, ok in run(local(a.api), local(a.mock), a.key, a.other_key):
        failed += not ok
        print("ok  " if ok else "FAIL", title, flush=True)
    print("\nPASSED" if not failed else f"\n{failed} check(s) failed")
    raise SystemExit(bool(failed))
