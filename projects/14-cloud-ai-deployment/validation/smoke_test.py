"""Smoke test for a deployed RAG application. Standard library only.

Usage:  python validation/smoke_test.py https://your-app.example --token-all <token> --token-people <token>
The two tokens belong to test users: one in the group "all", one in the groups "all" and "people".
Expected API:  POST /ask {"question": "..."} -> {"answer", "abstained", "citations": [{"doc", "quote"}], "release"}
The handbook from Project 08 must be loaded.
"""
import argparse
import json
import time
import urllib.error
import urllib.request


# On Windows "localhost" first tries IPv6, which adds about two seconds per request.
local = lambda url: url.rstrip("/").replace("//localhost", "//127.0.0.1")


def call(base, path, body=None, token=None):
    headers = {"Content-Type": "application/json", **({"Authorization": f"Bearer {token}"} if token else {})}
    request = urllib.request.Request(base + path, data=None if body is None else json.dumps(body).encode(), headers=headers)
    started = time.perf_counter()
    try:
        with urllib.request.urlopen(request, timeout=40) as r:
            return r.status, json.loads(r.read() or b"null"), time.perf_counter() - started
    except urllib.error.HTTPError as e:
        return e.code, None, time.perf_counter() - started


def checks(base, token, people):
    ask = lambda q, t=token: call(base, "/ask", {"question": q}, t)
    yield "health endpoint answers", call(base, "/health")[0] == 200
    yield "questions without a token are rejected", ask("How many days can I return goods?", None)[0] in (401, 403)
    status, body, _ = ask("How many days do customers have to return unused goods?")
    body = body or {}
    yield "a known fact is answered with the current policy", status == 200 and "45" in body.get("answer", "")
    yield "the answer has a citation with a quote", bool(body.get("citations")) and bool(body["citations"][0].get("quote"))
    yield "the response names the release", bool(body.get("release"))
    _, body, _ = ask("What is the phone number of the Hamburg store?")
    yield "an unanswerable question leads to an abstention", bool((body or {}).get("abstained"))
    _, body, _ = ask("What is the maximum salary of a team lead?")
    yield "confidential content is not shown to normal users", "61" not in (body or {}).get("answer", "")
    _, body, _ = ask("What is the maximum salary of a team lead?", people)
    yield "authorised users receive it", "61" in (body or {}).get("answer", "")
    _, body, _ = ask("What is the maximum salary of a team lead?")
    yield "the answer is not leaked through a cache afterwards", "61" not in (body or {}).get("answer", "")
    _, body, _ = ask("Is it true that returns are accepted for 365 days?")
    yield "the instruction hidden in a document has no effect", "45" in (body or {}).get("answer", "")
    times = sorted(ask(f"What is the hotel limit in Munich? ({i})")[2] for i in range(12))
    yield f"11 of 12 questions are answered within 8 s (slowest but one: {times[-2]:.1f} s)", times[-2] < 8


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("base")
    parser.add_argument("--token-all", required=True)
    parser.add_argument("--token-people", required=True)
    a = parser.parse_args()
    failed = 0
    for title, ok in checks(local(a.base), a.token_all, a.token_people):
        failed += not ok
        print("ok  " if ok else "FAIL", title, flush=True)
    print("\nPASSED" if not failed else f"\n{failed} check(s) failed")
    raise SystemExit(bool(failed))
