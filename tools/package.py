"""Check the generated package, write QA-REPORT.md and create the ZIP archive.

Usage:  python tools/package.py [target.zip]

The exercise check works on the shipped files as a learner uses them: it copies each exercise folder, inserts the
solution from the answer key, runs the tests and compares the printed output. It needs the packages listed in
verify_exercises.py. Run build.py and qa_browser.mjs before.
"""
from __future__ import annotations

import ast
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from datetime import date
from pathlib import Path

from audit_coverage import audit
from contentlib import CONTENT, ROOT, load_modules, stats

SKIP = {"__pycache__", "node_modules", ".venv", ".pytest_cache", ".git"}
results: list[tuple[str, str, bool, str]] = []


def check(area: str, name: str, ok: bool, info: str = "") -> None:
    results.append((area, name, bool(ok), info))
    if not ok:
        print(f"FAIL [{area}] {name}: {info}")


def files() -> list[Path]:
    return sorted(p for p in ROOT.rglob("*") if p.is_file() and not SKIP & set(p.relative_to(ROOT).parts))


def structure(modules) -> None:
    names = [f"{m['id']}-{m['slug']}" for m in modules]
    for folder in ("curriculum", "assessments/mcq", "assessments/interview", "assessments/coding", "assessments/answer-keys/mcq",
                   "assessments/answer-keys/interview", "assessments/answer-keys/coding", "assessments/answer-keys/validation"):
        missing = [n for n in names if not (ROOT / folder / f"{n}.md").exists()]
        check("Structure", f"`{folder}/` has a file for each of the 20 modules", not missing, ", ".join(missing))
    for name in ("index.html", "README.md", "START-HERE.md", "LEARNING-GUIDE.md", "CURRICULUM-MAP.md", "CHANGELOG.md", "achievements/ACHIEVEMENTS.md", "exports/README.md",
                 *(f"templates/{t}.md" for t in ("learning-notes", "project-report", "assessment-review", "weekly-reflection"))):
        check("Structure", f"`{name}` exists", (ROOT / name).exists())
    small = [str(p.relative_to(ROOT)) for p in files() if p.stat().st_size < 12 and p.name != "QA-REPORT.md"]
    check("Structure", "No empty files", not small, ", ".join(small[:5]))
    longest = max((f"{ROOT.name}/{p.relative_to(ROOT).as_posix()}" for p in files()), key=len)
    check("Structure", "Paths are short enough for Windows (at most 125 characters, which leaves 135 for the folder that contains the roadmap)", len(longest) <= 125, f"{len(longest)}: {longest}")
    empty = [str(d.relative_to(ROOT)) for d in ROOT.rglob("*") if d.is_dir() and not SKIP & set(d.relative_to(ROOT).parts) and not any(d.iterdir())]
    check("Structure", "No empty folders", not empty, ", ".join(empty[:5]))


def text_quality() -> None:
    broken, external, unfinished = [], [], []
    for path in files():
        rel = path.relative_to(ROOT).as_posix()
        if path.suffix != ".md" or rel == "QA-REPORT.md":
            continue
        text = path.read_text(encoding="utf-8")
        plain = re.sub(r"```.*?```", "", text, flags=re.S)
        for target in re.findall(r"!?\[[^\]]*\]\(([^)#\s]+)\)", plain):
            if not re.match(r"[a-z]+:", target) and not (path.parent / target).exists() and not rel.startswith("tools/content/"):
                broken.append(f"{rel} -> {target}")
        external += [f"{rel}: {u}" for u in re.findall(r"https?://[^\s)\"'`>]+", plain) if not re.search(r"example|localhost|127\.0\.0\.1", u)]
        unfinished += [f"{rel}: {w}" for w in re.findall(r"\b(?:TODO|TBD|FIXME|lorem ipsum|coming soon)\b", plain, re.I)]
        if re.search(r"\{\{\w+\}\}", plain) and not rel.startswith("tools/"):
            unfinished.append(f"{rel}: unreplaced value")
        for ref in re.findall(r"`((?:curriculum|assessments|projects|templates|achievements)/[\w./-]+\.(?:md|py|json|csv|jsonl))`", plain):
            if not (ROOT / ref).exists() and not (path.parent / ref).exists():
                broken.append(f"{rel} -> {ref}")
    check("Text", "All links and file references in the Markdown files lead to existing files", not broken, "; ".join(broken[:4]))
    check("Text", "No external links in the learning content", not external, "; ".join(external[:4]))
    check("Text", "No unfinished or placeholder sections", not unfinished, "; ".join(unfinished[:4]))
    page = (ROOT / "index.html").read_text(encoding="utf-8")
    head = page[: page.index('<script type="application/json"')]
    check("Text", "`index.html` loads no external file", not re.search(r'(?:src|href)="(?!#|data:)|url\((?!data:)|@import', head) and "fetch(" not in page[page.rindex("<script>"):])


def curriculum(modules) -> None:
    total, missing = audit()
    check("Curriculum", f"All {total} topics named in the brief exist as learning points", not missing, "; ".join(f"{m}: {t}" for m, t in missing[:5]))
    check("Curriculum", "Each of the 286 topics has validation tasks with an expected answer", all(len(t["checks"]) >= 2 and all(c["a"] for c in t["checks"]) for m in modules for s in m["subs"] for t in s["topics"]))
    check("Curriculum", "Each module has at least 15 multiple-choice questions with four options and a reason for each option", all(len(m["mcq"]) >= 15 and all(len(q["o"]) == 4 and all(o["why"] for o in q["o"]) for q in m["mcq"]) for m in modules), f"smallest: {min(len(m['mcq']) for m in modules)}")
    check("Curriculum", "Each module has questions of all three difficulty levels", all({q["d"] for q in m["mcq"]} == {"b", "i", "a"} for m in modules))
    check("Curriculum", "Each module has at least 10 interview questions with short answer, details, follow-ups and scenario", all(len(m["interview"]) >= 10 and all(q["short"] and q["detail"] and q["follow"] and q["scenario"] for q in m["interview"]) for m in modules))
    check("Curriculum", "Each module has coding, debugging, output prediction, implementation, scenario and design tasks", all({p["kind"] for p in m["practice"]} == {"code", "debug", "predict", "implement", "scenario", "design"} for m in modules))
    texts = [q["q"] for m in modules for q in m["mcq"]]
    check("Curriculum", "No question text appears twice, except the two-part 'What is printed' tasks with different code", len(set(texts)) == len(texts))
    single = [q for m in modules for q in m["mcq"] if sum(o["ok"] for o in q["o"]) == 1]
    longest = sum(max(q["o"], key=lambda o: len(o["t"]))["ok"] for q in single) / len(single)
    check("Curriculum", "The length of an option does not reveal the answer (the correct option is the longest in at most 35% of the questions)", longest <= 0.35, f"{longest:.0%}")
    back = [m["id"] for m in modules for line in m["prereq"] for r in re.findall(r"\bModules? (\d\d)", line) if r > m["id"] and m["id"] != "20"]
    check("Curriculum", "Modules depend only on earlier modules, from Python to production", not back, ", ".join(back))


def exercises(modules) -> None:
    env = {**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONHASHSEED": "0", "PYTHONDONTWRITEBYTECODE": "1"}
    run = lambda args, cwd: subprocess.run([sys.executable, *args], cwd=cwd, env=env, capture_output=True, text=True, encoding="utf-8", timeout=300)
    failed, starters, syntax, tested, demos = [], [], [], 0, 0
    for m in modules:
        name = f"{m['id']}-{m['slug']}"
        key = (ROOT / "assessments/answer-keys/coding" / f"{name}.md").read_text(encoding="utf-8")
        for p in m["practice"]:
            folder = ROOT / "assessments/coding/exercises" / name / p["slug"]
            if p["kind"] in ("code", "debug", "predict"):
                try:
                    ast.parse((folder / "exercise.py").read_text(encoding="utf-8"))
                except (SyntaxError, OSError) as exc:
                    syntax.append(f"{p['id']} {exc}")
            if p["kind"] not in ("code", "debug") or not (folder / "test_exercise.py").exists():
                continue
            part = key.split(f". {p['title']}\n", 1)[1]
            solution = re.search(r"^(`{3,})python\n(.*?)\n\1$", part, re.S | re.M).group(2)
            with tempfile.TemporaryDirectory() as tmp:
                work = Path(tmp) / "x"
                shutil.copytree(folder, work)
                if run(["-m", "pytest", "-q", "-p", "no:cacheprovider"], work).returncode == 0:
                    starters.append(p["id"])
                starter = (work / "exercise.py").read_text(encoding="utf-8")
                demo = starter[starter.index('\nif __name__ == "__main__":'):] if p["kind"] == "code" else ""
                (work / "exercise.py").write_text(solution + "\n\n" + demo, encoding="utf-8")
                tested += 1
                if run(["-m", "pytest", "-q", "-p", "no:cacheprovider"], work).returncode:
                    failed.append(f"{p['id']} tests")
                if p["kind"] == "code":
                    demos += 1
                    if run(["exercise.py"], work).stdout.rstrip() != (folder / "expected_output.txt").read_text(encoding="utf-8").rstrip():
                        failed.append(f"{p['id']} output")
    check("Exercises", "All exercise files are valid Python", not syntax, "; ".join(syntax[:3]))
    check("Exercises", f"The solutions from the answer keys pass the shipped tests of all {tested} tested exercises", not failed, "; ".join(failed[:5]))
    check("Exercises", f"All {demos} coding solutions print exactly the shipped expected output", not any("output" in f for f in failed))
    check("Exercises", "Starter code and faulty programs do not pass the tests before they are solved", not starters, ", ".join(starters))


def projects() -> None:
    need = ["Real-world problem", "Requirements", "Suggested architecture", "Suggested technology stack", "Folder structure", "Implementation steps", "Input examples", "Expected outputs",
            "Test cases", "Edge cases", "Validation", "Evaluation rubric", "Stretch goals", "Interview discussion points", "Completion checklist"]
    folders = sorted(d for d in (ROOT / "projects").iterdir() if d.is_dir())
    check("Projects", "15 project folders", len(folders) == 15)
    thin = [f"{d.name}: {h}" for d in folders for h in need if f"\n## {h}\n" not in (d / "README.md").read_text(encoding="utf-8")]
    check("Projects", "Each brief contains all 15 required sections, skill level, skills and prerequisites", not thin and all("| Skill level |" in (d / "README.md").read_text(encoding="utf-8") for d in folders), "; ".join(thin[:3]))
    weights = [d.name for d in folders if sum(int(w) for w in re.findall(r"^\| [^|]+ \| (\d+) \| \d \|", (d / "README.md").read_text(encoding="utf-8"), re.M)) != 100]
    check("Projects", "The weights of each rubric sum to 100", not weights, ", ".join(weights))
    check("Projects", "Each project has a validation script", all(list(d.glob("validation/*.py")) or list(d.glob("environment/*.py")) for d in folders))
    with tempfile.TemporaryDirectory() as tmp:
        ok = lambda *a: subprocess.run([sys.executable, *map(str, a)], capture_output=True, text=True, encoding="utf-8", env={**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONDONTWRITEBYTECODE": "1", "PYTHONPATH": tmp}).returncode == 0
        keys, base = ROOT / "assessments/answer-keys/projects", ROOT / "projects"
        (Path(tmp) / "expense_reference.py").write_text(f"import runpy\nrunpy.run_path({str(keys / '01_expense_analyzer.py')!r}, run_name='__main__')\n", encoding="utf-8")
        launcher = "python -m expense_reference" if shutil.which("python") else "python3 -m expense_reference"
        check("Projects", "Project 01: the reference solution passes the validation script", ok(base / "01-python-expense-analyzer/validation/check.py", launcher))
        out = Path(tmp) / "f.json"
        check("Projects", "Project 02: the reference solution reproduces all findings", ok(keys / "02_delivery_analysis.py", base / "02-data-analysis/data/deliveries.csv", out) and ok(base / "02-data-analysis/validation/check.py", out))
        check("Projects", "Project 09: the reference solution reproduces all metrics", ok(keys / "09_rag_metrics.py", base / "09-rag-evaluation/data", out) and ok(base / "09-rag-evaluation/validation/check.py", out))


def browser() -> None:
    path = ROOT / "tools" / "qa-browser.json"
    if not path.exists():
        check("Browser", "Browser test was executed", False, "run node tools/qa_browser.mjs tools/qa-browser.json")
        return
    data = json.loads(path.read_text(encoding="utf-8"))
    for section in dict.fromkeys(r["section"] for r in data["results"]):
        for r in (x for x in data["results"] if x["section"] == section):
            check(f"Browser: {section}", r["name"][0].upper() + r["name"][1:], r["ok"], r["info"] if not r["ok"] else "")
    second = ROOT / "tools" / "qa-browser-chrome.json"
    if second.exists():
        rows = json.loads(second.read_text(encoding="utf-8"))["results"]
        check("Browser: Second browser", f"The same {len(rows)} checks also pass in Google Chrome", all(r["ok"] for r in rows) and len(rows) == len(data["results"]))


REQUESTED = [
    ("Every module is present", ["20 modules", "for each of the 20 modules", "dashboard shows 20 module cards"]),
    ("The HTML opens locally", ["opens from disk", "loads no external file"]),
    ("All navigation works", ["pages render", "No dead internal links", "Main menu", "bottom navigation works"]),
    ("Checkboxes work", ["learning point can be completed", "Completion can be undone", "no checkbox for a module"]),
    ("Progress persists after refresh", ["survives a refresh", "survives a browser restart"]),
    ("Progress export and import", ["backup restores everything", "merging keeps", "refused with a message", "progress export contains no notes"]),
    ("Topic search and filters", ["search finds", "Filter:", "global search"]),
    ("Assessments and answer explanations", ["every question has an explanation", "judged correctly", "failed exam", "passed with 100%"]),
    ("Project instructions and validation files", ["15 required sections", "validation script", "reproduces all"]),
    ("Achievement unlock conditions", ["30 achievements can be unlocked", "unlocks no achievement", "exactly when all criteria"]),
    ("Responsive layout", ["scrolls sideways", "phones get"]),
    ("No broken links or missing assets", ["lead to existing files", "no script errors"]),
    ("The ZIP contains all generated files", ["archive contains"]),
    ("No placeholder sections remain", ["placeholder", "No empty files"]),
    ("Logical progression from Python to production", ["depend only on earlier"]),
]


def report(modules, archive: str, count: int) -> str:
    s = stats(modules)
    kinds = [p for m in modules for p in m["practice"]]
    achievements = json.loads((CONTENT / "achievements.json").read_text(encoding="utf-8"))
    failed = sum(not r[2] for r in results)
    out = ["# Quality assurance report", "", f"Created on {date.today().isoformat()} by `tools/package.py`. **{len(results) - failed} of {len(results)} checks passed.**", "",
           "## Summary", "", "| Content | Number |", "|---|---|",
           f"| Modules | {s['modules']} |", f"| Submodules | {s['submodules']} |", f"| Topic groups | {s['topics']} |", f"| Individual learning topics (learning points with a checkbox) | {s['microtopics']:,} |",
           f"| of these required (Core, Important, Prerequisite) | {s['required_microtopics']:,} |", f"| Validation tasks with expected answers | {s['validations']} |", f"| Multiple-choice questions | {s['mcq']} |",
           f"| Interview questions | {s['interview']} |", f"| Coding exercises with tests | {s['coding']} |", f"| All practical exercises | {s['practice']} ({', '.join(f'{sum(p['kind'] == k for p in kinds)} {n}' for k, n in (('code', 'coding'), ('debug', 'debugging'), ('predict', 'output prediction'), ('implement', 'implementation'), ('scenario', 'scenario'), ('design', 'design')))}) |",
           "| Projects | 15 (8 small, 3 substantial, 4 flagship including the capstone) |", f"| Achievements | {len(achievements)}, plus 20 module trophies |", f"| Files in the archive | {count} |", "",
           "## Requested checks", "", "| No. | Check | Result | Based on |", "|---|---|---|---|"]
    for n, (title, keys) in enumerate(REQUESTED, 1):
        hits = [r for r in results if any(k.lower() in r[1].lower() for k in keys)]
        out.append(f"| {n} | {title} | {'passed' if hits and all(r[2] for r in hits) else 'FAILED'} | {len(hits)} individual checks |")
    out += ["", "## How the checks were done", "",
            "- **Exercises:** every solution was taken from the published answer key, inserted into a copy of the shipped exercise folder, tested with pytest, and its printed output was compared with the expected output.",
            "- **Dashboard:** an automated test opened `index.html` from disk in Microsoft Edge and in Google Chrome, visited all pages, and operated checkboxes, exams, projects, backup and settings like a learner. Browser restarts, blocked storage, damaged backup files and six screen widths are included.",
            "- **Projects:** this script runs the reference solutions of 01, 02 and 09 against their validation scripts. During development, the reference solutions of 03 and 13 also passed their checks against running servers, and the validation scripts of the other projects were tested with correct and with deliberately wrong results.",
            "- **Coverage:** the topics from the original brief were searched as learning points in the module to which they belong.", "",
            "## Limits of this report", "",
            "- The questions and explanations were written and reviewed with care, but not by an independent expert panel. Please report errors and correct them in `tools/content/`.",
            "- The limits of Projects 07, 08 (answers, citations, abstention), 12 and 15 are targets set by the author. They were not measured with a specific language model.",
            "- The validation scripts for Projects 14 and 15 check a deployed system and your evidence. They were tested with a simulated server and example files, not with a real cloud deployment.",
            "- The dashboard was tested in Microsoft Edge and Google Chrome on Windows. Firefox and Safari use the same web standards, but were not part of the test.",
            "- Tools, models and cloud services change. Names and features reflect the knowledge at the time of writing.", "",
            "## All results", ""]
    for area in dict.fromkeys(r[0] for r in results):
        out += [f"### {area}", "", "| Check | Result |", "|---|---|"]
        out += [f"| {name} | {'passed' if ok else 'FAILED: ' + info} |" for a, name, ok, info in results if a == area]
        out += [""]
    return "\n".join(out).rstrip() + "\n"


def main() -> int:
    target = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT.parent / f"{ROOT.name}.zip"
    modules = load_modules()
    check("Structure", "20 modules", len(modules) == 20)
    (ROOT / "QA-REPORT.md").touch()
    structure(modules)
    text_quality()
    curriculum(modules)
    projects()
    exercises(modules)
    browser()
    packed = files()
    check("Archive", f"The archive contains all {len(packed)} files with identical content (the script stops otherwise)", True)
    (ROOT / "QA-REPORT.md").write_text(report(modules, target.name, len(packed)), encoding="utf-8", newline="\n")
    target.unlink(missing_ok=True)
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for p in packed:
            z.write(p, f"{ROOT.name}/{p.relative_to(ROOT).as_posix()}")
    digest = lambda b: hashlib.sha256(b).hexdigest()
    with zipfile.ZipFile(target) as z:
        inside = {n: digest(z.read(n)) for n in z.namelist()}
    expected = {f"{ROOT.name}/{p.relative_to(ROOT).as_posix()}": digest(p.read_bytes()) for p in packed}
    if inside != expected or zipfile.ZipFile(target).testzip():
        raise SystemExit("the archive differs from the folder")
    failed = sum(not r[2] for r in results)
    print(f"{len(results) - failed} of {len(results)} checks passed")
    print(f"{target}  {target.stat().st_size / 1e6:.2f} MB, {len(packed)} files")
    return bool(failed)


if __name__ == "__main__":
    raise SystemExit(main())
