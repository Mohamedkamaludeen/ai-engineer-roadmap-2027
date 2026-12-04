"""Execute every coding exercise and record its verified output.

For each exercise in tools/content/practice/ this script:
  * code    - runs the reference solution against its pytest tests, confirms the
              starter code does NOT already pass, then records what the demo prints
  * predict - runs the program and records what it prints
  * debug   - runs the fixed program (and its tests when present)

Outputs are written to tools/content/verified-outputs.json, which build.py reads.

Usage:  python tools/verify_exercises.py [module ids...]
Needs:  pytest, numpy, pandas, scikit-learn, pydantic, fastapi, httpx, torch
        (an exercise lists its own extras under @needs; it is skipped when missing)
"""
from __future__ import annotations

import importlib.util
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

from contentlib import CONTENT, load_modules, with_demo

ENV = {**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONHASHSEED": "0", "PYTHONDONTWRITEBYTECODE": "1"}


def run(args, cwd, timeout=180):
    return subprocess.run([sys.executable, *args], cwd=cwd, capture_output=True, text=True,
                          encoding="utf-8", env=ENV, timeout=timeout)


def main() -> int:
    only = sys.argv[1:] or None
    out_path = CONTENT / "verified-outputs.json"
    outputs = json.loads(out_path.read_text(encoding="utf-8")) if out_path.exists() else {}
    failures, checked, skipped = [], 0, []
    for mod in load_modules(only):
        for p in mod["practice"]:
            needs = (p.get("needs") or "").replace(",", " ").split()
            if any(importlib.util.find_spec(n) is None for n in needs):
                skipped.append(p["id"])
                continue
            kind = p["kind"]
            if kind not in ("code", "predict", "debug"):
                continue
            checked += 1
            with tempfile.TemporaryDirectory() as tmp:
                d = Path(tmp)
                if kind == "code":
                    (d / "exercise.py").write_text(with_demo(p["solution"], p["demo"]), encoding="utf-8")
                    (d / "test_exercise.py").write_text(p["tests"], encoding="utf-8")
                    r = run(["-m", "pytest", "-q", "-p", "no:cacheprovider", "test_exercise.py"], d)
                    if r.returncode:
                        failures.append((p["id"], "solution fails tests", r.stdout[-2500:]))
                        continue
                    r = run(["exercise.py"], d)
                    if r.returncode or not r.stdout.strip():
                        failures.append((p["id"], "demo failed", (r.stdout + r.stderr)[-1500:]))
                        continue
                    outputs[p["id"]] = r.stdout.rstrip().replace("\r\n", "\n")
                    (d / "exercise.py").write_text(p["starter"], encoding="utf-8")
                    r = run(["-m", "pytest", "-q", "-p", "no:cacheprovider", "test_exercise.py"], d)
                    if r.returncode == 0:
                        failures.append((p["id"], "starter already passes the tests", ""))
                elif kind == "predict":
                    (d / "main.py").write_text(p["code"], encoding="utf-8")
                    r = run(["main.py"], d)
                    if r.returncode:
                        failures.append((p["id"], "program crashed", r.stderr[-1500:]))
                        continue
                    outputs[p["id"]] = r.stdout.rstrip().replace("\r\n", "\n")
                else:
                    (d / "exercise.py").write_text(p["solution"], encoding="utf-8")
                    r = run(["exercise.py"], d)
                    if r.returncode:
                        failures.append((p["id"], "fixed program crashed", r.stderr[-1500:]))
                        continue
                    if r.stdout.strip():
                        outputs[p["id"]] = r.stdout.rstrip().replace("\r\n", "\n")
                    if p.get("tests"):
                        (d / "test_exercise.py").write_text(p["tests"], encoding="utf-8")
                        r = run(["-m", "pytest", "-q", "-p", "no:cacheprovider", "test_exercise.py"], d)
                        if r.returncode:
                            failures.append((p["id"], "fixed program fails tests", r.stdout[-2000:]))
                        (d / "exercise.py").write_text(p["code"], encoding="utf-8")
                        r = run(["-m", "pytest", "-q", "-p", "no:cacheprovider", "test_exercise.py"], d)
                        if r.returncode == 0:
                            failures.append((p["id"], "buggy program passes the tests", ""))
    out_path.write_text(json.dumps(outputs, indent=1, ensure_ascii=False, sort_keys=True), encoding="utf-8")
    print(f"executed {checked} exercises, {len(failures)} failure(s), {len(skipped)} skipped {skipped or ''}")
    for pid, why, log in failures:
        print(f"\n### {pid}: {why}\n{log}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
