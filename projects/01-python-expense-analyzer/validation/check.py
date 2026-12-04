"""Compare the output of your expense analyzer with the expected files.

Usage:  python validation/check.py "python -m expense_analyzer"
The command must accept:  <command> <csv_file> --out <folder>
"""
import shlex
import subprocess
import sys
import tempfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
CASES = {"main": "expenses.csv", "small": "expenses_small.csv", "empty": "expenses_empty.csv"}
FILES = ["summary.json", "report.txt", "invalid_records.csv"]


def main():
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    command = shlex.split(sys.argv[1], posix=sys.platform != "win32")
    failures = 0
    for case, source in CASES.items():
        with tempfile.TemporaryDirectory() as out:
            run = subprocess.run([*command, str(BASE / "data" / source), "--out", out], capture_output=True, text=True, encoding="utf-8")
            if run.returncode:
                print(f"FAIL {case}: exit code {run.returncode}\n{run.stderr[-600:]}")
                failures += 1
                continue
            for name in FILES:
                expected = (BASE / "expected" / case / name).read_text(encoding="utf-8").splitlines()
                path = Path(out) / name
                actual = path.read_text(encoding="utf-8").splitlines() if path.exists() else ["<file missing>"]
                if actual == expected:
                    print(f"ok   {case}/{name}")
                    continue
                failures += 1
                print(f"FAIL {case}/{name}")
                for number in range(max(len(actual), len(expected))):
                    a = actual[number] if number < len(actual) else "<no line>"
                    e = expected[number] if number < len(expected) else "<no line>"
                    if a != e:
                        print(f"     line {number + 1}\n       expected: {e}\n       yours:    {a}")
                        break
    run = subprocess.run([*command, "does-not-exist.csv"], capture_output=True, text=True, encoding="utf-8")
    good = run.returncode == 2 and run.stderr.strip() and "Traceback" not in run.stderr
    print("ok   missing file gives exit code 2 and a message" if good else "FAIL missing file must give exit code 2 and a message on stderr without a traceback")
    failures += not good
    print("\nPASSED" if not failures else f"\n{failures} check(s) failed")
    return bool(failures)


if __name__ == "__main__":
    raise SystemExit(main())
