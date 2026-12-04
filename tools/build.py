"""Generate every Markdown file, answer key, exercise folder, badge and index.html.

    python tools/build.py          # standard library only

Sources: tools/content/ (text), projects/*/README.md, assets/ (styles, scripts, fonts, template).
Change the sources and run this file again. Do not edit generated files by hand.
"""
from __future__ import annotations

import base64
import hashlib
import json
import math
import random
import re
import shutil
import sys
from datetime import date
from pathlib import Path

from contentlib import (CHECK_KINDS, CONTENT, DIFFICULTY, LABELS, PRACTICE_KINDS, REQUIRED_LABELS, ROOT,
                        lint_module, load_modules, stats, with_demo)

VERSION = "1.0.0"
ASSETS = ROOT / "assets"
LETTERS = "ABCD"
written: list[Path] = []


def write(rel: str, text: str) -> None:
    path = ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip() + "\n", encoding="utf-8", newline="\n")
    written.append(path)


def fence(code: str, lang: str = "python") -> str:
    ticks = "````" if "```" in code else "```"
    return f"{ticks}{lang}\n{code.rstrip()}\n{ticks}"


def bullets(items) -> str:
    return "\n".join(f"- {x}" for x in items)


def file_name(mod: dict) -> str:
    return f"{mod['id']}-{mod['slug']}"


# --------------------------------------------------------------------------
# Curriculum
# --------------------------------------------------------------------------
def criteria(mod: dict) -> list[str]:
    required = sum(k["l"] in REQUIRED_LABELS for s in mod["subs"] for t in s["topics"] for k in t["micro"])
    checks = sum(len(t["checks"]) for s in mod["subs"] for t in s["topics"] if t["label"] in REQUIRED_LABELS)
    rows = [
        f"All {required} required learning points are marked as learned (Core, Important and Prerequisite)",
        f"All {checks} validation tasks of required topics are confirmed",
        "Module exam passed with at least 80% (adjustable in the settings)",
        f"At least {math.ceil(len(mod['practice']) / 2)} of {len(mod['practice'])} practical exercises are completed",
        f"At least {math.ceil(len(mod['interview']) / 2)} of {len(mod['interview'])} interview questions are rated \"confident\"",
    ]
    if mod["id"] == "20":
        rows.append("At least three projects are completed, and at least one of them is a flagship project")
    return rows


def curriculum_md(mod: dict, stage: dict, projects: list[dict]) -> str:
    name = file_name(mod)
    out = [f"# Module {mod['id']} — {mod['title']}", "", mod["summary"], "",
           f"**Stage:** {stage['title']} · **Milestone:** {mod['milestone']}", "",
           "## Learning objectives", "", bullets(mod["objectives"]), "",
           "## Prerequisites", "", bullets(mod["prereq"]), "",
           "## What changes for a software engineer", "",
           "**You can reuse:**", "", bullets(mod["reuse"]), "", "**You need to extend:**", "", bullets(mod["extend"]), ""]
    if mod["depth"]:
        out += ["## How deep to go", "", bullets(mod["depth"]), ""]
    out += ["## Topic hierarchy", "",
            "Labels: **Core** (needed by everyone), **Important** (needed in most roles), **Prerequisite**, **Advanced** and **Optional** (never block completion). "
            "A label after a learning point overrides the label of its topic.", ""]
    for n, sub in enumerate(mod["subs"], 1):
        out += [f"### {n}. {sub['title']}", "", f"*{sub['why']}*", ""]
        for topic in sub["topics"]:
            out += [f"#### {topic['title']} `{LABELS[topic['label']]}`", ""]
            out += [f"- [ ] {k['t']}" + (f" `{LABELS[k['l']]}`" if k["l"] != topic["label"] else "") for k in topic["micro"]]
            out += ["", "**Validate yourself:**", ""]
            out += [f"{i}. *{CHECK_KINDS[c['kind']]}:* {c['q']}" for i, c in enumerate(topic["checks"], 1)]
            out += [""]
    related = [p for p in projects if mod["id"] in p["modules"]]
    out += ["## Practical exercises", "", bullets(mod["exercises"]), "",
            "## Assessments", "",
            f"- Multiple choice ({len(mod['mcq'])} questions): `assessments/mcq/{name}.md`",
            f"- Interview questions ({len(mod['interview'])}): `assessments/interview/{name}.md`",
            f"- Practical tasks ({len(mod['practice'])}, including {sum(p['kind'] == 'code' for p in mod['practice'])} coding challenges with tests): `assessments/coding/{name}.md`",
            f"- Answers to the validation tasks above: `assessments/answer-keys/validation/{name}.md`", ""]
    if related:
        out += ["## Related projects", "", bullets(f"Project {p['id']} — {p['title']}: `projects/{p['folder']}/README.md`" for p in related), ""]
    out += ["## Completion criteria", "", "\n".join(f"- [ ] {c}" for c in criteria(mod)), "",
            f"**Milestone achievement:** {mod['milestone']}"]
    return "\n".join(out)


def validation_md(mod: dict) -> str:
    out = [f"# Validation answers — Module {mod['id']}: {mod['title']}", "",
           "Answer first, then compare. Your wording may differ. What counts is that the same facts and reasons appear, and that tasks give the same result.", ""]
    for n, sub in enumerate(mod["subs"], 1):
        out += [f"## {n}. {sub['title']}", ""]
        for topic in sub["topics"]:
            out += [f"### {topic['title']}", ""]
            for i, c in enumerate(topic["checks"], 1):
                out += [f"{i}. *{CHECK_KINDS[c['kind']]}:* {c['q']}", "", f"   **Expected:** {c['a']}", ""]
    return "\n".join(out)


# --------------------------------------------------------------------------
# Assessments
# --------------------------------------------------------------------------
def ordered_options(q: dict) -> list[dict]:
    """A fixed, balanced order for the printed files. The app shuffles again for every exam."""
    options = list(q["o"])
    random.Random(int(hashlib.sha256(q["id"].encode()).hexdigest(), 16)).shuffle(options)
    return options


def mcq_md(mod: dict) -> tuple[str, str]:
    name = file_name(mod)
    ask = [f"# Multiple choice — Module {mod['id']}: {mod['title']}", "",
           f"{len(mod['mcq'])} questions. Suggested passing score: 80%. Questions with several correct answers say so; they count only if all correct options and no wrong ones are chosen.", "",
           f"Answers and explanations: `assessments/answer-keys/mcq/{name}.md`. The module exam in `index.html` selects and orders questions randomly.", ""]
    key = [f"# Answer key — Module {mod['id']}: {mod['title']}", ""]
    for n, q in enumerate(mod["mcq"], 1):
        options = ordered_options(q)
        right = [LETTERS[i] for i, o in enumerate(options) if o["ok"]]
        ask += [f"## Question {n}", "", f"*{DIFFICULTY[q['d']]} · {mod['subs'][q['s'] - 1]['title']}*", "", q["q"], ""]
        ask += [f"- **{LETTERS[i]}.** {o['t']}" for i, o in enumerate(options)] + [""]
        first = q["q"].splitlines()[0]
        key += [f"## Question {n}: {', '.join(right)}", "", f"*{first}*", "", q["e"], ""]
        key += [f"- **{LETTERS[i]}** {'is correct' if o['ok'] else 'is wrong'}. {o['why']}" for i, o in enumerate(options)] + [""]
    return "\n".join(ask), "\n".join(key)


def interview_md(mod: dict) -> tuple[str, str]:
    name = file_name(mod)
    ask = [f"# Interview questions — Module {mod['id']}: {mod['title']}", "",
           "Answer aloud: first in about 30 seconds, then in depth. Continue with the follow-up questions and the scenario.", "",
           f"Expected answers: `assessments/answer-keys/interview/{name}.md`", ""]
    key = [f"# Interview answers — Module {mod['id']}: {mod['title']}", ""]
    for n, q in enumerate(mod["interview"], 1):
        ask += [f"## {n}. {q['q']}", "", f"*{DIFFICULTY[q['d']]} · {mod['subs'][q['s'] - 1]['title']}*", "", "**Follow-up questions**", "", bullets(q["follow"]), "", f"**Scenario:** {q['scenario']}", ""]
        key += [f"## {n}. {q['q']}", "", f"**Short answer (what must be in the first 30 seconds):** {q['short']}", "", f"**Detailed answer:** {q['detail']}", "",
                f"**Be ready for:** {' '.join(q['follow'])}", ""]
    return "\n".join(ask), "\n".join(key)


def coding_md(mod: dict) -> tuple[str, str]:
    name = file_name(mod)
    ask = [f"# Practical tasks — Module {mod['id']}: {mod['title']}", "",
           f"Solutions and explanations: `assessments/answer-keys/coding/{name}.md`", "",
           "**How to work on a coding challenge:** open its folder, complete `exercise.py`, then run `python -m pytest` in that folder. "
           "Running `python exercise.py` prints the demo. Compare it with `expected_output.txt`. Some tasks need extra packages, which are named in the task.", ""]
    key = [f"# Solutions — Module {mod['id']}: {mod['title']}", ""]
    for n, p in enumerate(mod["practice"], 1):
        kind, folder = p["kind"], f"assessments/coding/exercises/{name}/{p['slug']}"
        head = f"## {n}. {p['title']}"
        ask += [head, "", f"*{PRACTICE_KINDS[kind]} · {DIFFICULTY[p['d']]} · {mod['subs'][p['s'] - 1]['title']}*", ""]
        if p.get("needs"):
            ask += [f"Needs: {p['needs']}", ""]
        if kind in ("code", "debug", "predict"):
            ask += [f"Folder: `{folder}/`", ""]
        ask += ["**Problem**", "", p["problem"], ""]
        if p.get("input"):
            ask += ["**Input**", "", p["input"], ""]
        if p.get("constraints"):
            ask += ["**Constraints**", "", bullets(p["constraints"]), ""]
        if kind == "code":
            ask += ["**Starter code**", "", fence(p["starter"]), "", "**Demo program**", "", fence(p["demo"]), "", "**Expected output of the demo**", "", fence(p["output"], "text"), "",
                    "**Edge cases**", "", bullets(p["edge"]), ""]
        elif kind in ("debug", "predict"):
            ask += ["**Program**", "", fence(p["code"]), ""]
        else:
            ask += ["**Expected result**", "", p["expect"], ""]
        ask += ["**Validation criteria**", "", "\n".join(f"- [ ] {c}" for c in p["criteria"]), ""]
        key += [head, "", f"*{PRACTICE_KINDS[kind]}*", ""]
        if kind in ("code", "debug"):
            key += ["**Reference solution**", "", fence(p["solution"]), ""]
            if kind == "debug" and p.get("output"):
                key += ["**Output of the corrected program**", "", fence(p["output"], "text"), ""]
        elif kind == "predict":
            key += ["**Output**", "", fence(p["output"], "text"), ""]
        else:
            key += ["**Model answer**", "", p["solution"], ""]
        key += ["**Explanation**", "", p["explain"], ""]
    return "\n".join(ask), "\n".join(key)


def exercise_files(mod: dict) -> None:
    for p in mod["practice"]:
        base = f"assessments/coding/exercises/{file_name(mod)}/{p['slug']}"
        title = f'"""{p["title"]} (task {p["id"]})\n\nThe problem is described in assessments/coding/{file_name(mod)}.md\n"""\n'
        if p["kind"] == "code":
            write(f"{base}/exercise.py", with_demo(title + p["starter"], p["demo"]))
            write(f"{base}/test_exercise.py", p["tests"])
            write(f"{base}/expected_output.txt", p["output"])
        elif p["kind"] == "debug":
            write(f"{base}/exercise.py", title + p["code"])
            if p.get("tests"):
                write(f"{base}/test_exercise.py", p["tests"])
        elif p["kind"] == "predict":
            write(f"{base}/exercise.py", title + p["code"])


# --------------------------------------------------------------------------
# Projects
# --------------------------------------------------------------------------
def load_projects(meta: dict) -> list[dict]:
    projects = []
    for p in meta["projects"]:
        text = (ROOT / "projects" / p["folder"] / "README.md").read_text(encoding="utf-8")
        table = dict(re.findall(r"^\| (Skill level|Skills covered|Prerequisites|Type) \| (.+?) \|$", text, re.M))
        title = re.match(r"# Project \d+ — (.+)", text).group(1)
        problem = re.search(r"## Real-world problem\n+(.+?)\n", text).group(1)
        rubric = [{"name": a.strip(), "w": int(b), "min": int(c), "full": d.strip()}
                  for a, b, c, d in re.findall(r"^\| ([^|]+) \| (\d+) \| (\d) \| ([^|]+) \|$", text, re.M)]
        checklist = re.findall(r"^- \[ \] (.+)$", text.split("## Completion checklist")[1], re.M)
        body = text.split("## Real-world problem", 1)[1]
        body = "## Real-world problem" + body.split("## Evaluation rubric")[0] + "## Stretch goals" + body.split("## Stretch goals")[1].split("## Completion checklist")[0]
        projects.append({**p, "title": title, "level": table["Skill level"], "skills": table["Skills covered"], "needs": table["Prerequisites"], "type": table["Type"],
                         "problem": problem, "body": body.strip(), "rubric": rubric, "checklist": checklist})
    return projects


# --------------------------------------------------------------------------
# Badges
# --------------------------------------------------------------------------
def star(cx=48, cy=48, r=44) -> str:
    """Eight-pointed star: two squares, one of them rotated by 45 degrees."""
    inner = r * math.cos(math.pi / 4) / math.cos(math.pi / 8)
    points = []
    for i in range(16):
        radius, angle = (r if i % 2 == 0 else inner), math.pi * i / 8 - math.pi / 2
        points.append(f"{cx + radius * math.cos(angle):.2f},{cy + radius * math.sin(angle):.2f}")
    return " ".join(points)


def badge_svg(glyph: str, name: str) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96 96" width="96" height="96" role="img" aria-label="{name}">'
            f'<polygon points="{star()}" fill="#0f5f56"/><polygon points="{star(r=39)}" fill="none" stroke="#e9b44c" stroke-width="1.5"/>'
            f'<circle cx="48" cy="48" r="24" fill="#0b2422"/><g transform="translate(30 30) scale(1.5)" fill="none" stroke="#f4d38a" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">{glyph}</g></svg>')


def trophy_svg(number: str, title: str) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96 96" width="96" height="96" role="img" aria-label="Module {number} trophy: {title}">'
            f'<polygon points="{star()}" fill="#e9b44c"/><polygon points="{star(r=39)}" fill="none" stroke="#0b2422" stroke-width="1.5"/>'
            f'<circle cx="48" cy="48" r="24" fill="#0b2422"/><text x="48" y="57" text-anchor="middle" font-family="Georgia, serif" font-size="27" font-weight="700" fill="#f4d38a">{int(number)}</text></svg>')


def rule_text(rule: dict, mods: dict, projects: dict) -> str:
    m, p = rule.get("m"), rule.get("p")
    title = f"Module {m} ({mods[m]['short']})" if m else ""
    return {
        "micro": lambda: f"Learn {rule['pct']}% of the required learning points of {title}",
        "checks": lambda: f"Confirm {rule['n']} validation tasks of {title}",
        "exam": lambda: f"Pass the exam of {title}",
        "module": lambda: f"Complete {title} with all its criteria",
        "code": lambda: f"Complete all coding challenges of {title}",
        "project": lambda: f"Complete Project {p} ({projects[p]['title']})",
        "projectsBig": lambda: f"Complete {rule['n']} substantial or flagship projects",
        "projectsSmall": lambda: f"Complete {rule['n']} small projects",
        "modulesAll": lambda: "Complete all 20 modules",
        "interviewN": lambda: f"Rate {rule['n']} interview questions as confident",
        "codeN": lambda: f"Complete {rule['n']} coding challenges",
        "perfect": lambda: "Reach 100% in a module exam",
        "comeback": lambda: "Pass a module exam after failing it before",
        "revised": lambda: f"Finish the revision of {rule['n']} topics",
        "days": lambda: f"Be active on {rule['n']} different days",
        "journal": lambda: f"Write {rule['n']} journal entries",
        "notes": lambda: f"Write notes for {rule['n']} topics",
    }[rule["t"]]()


def achievements_md(items, modules) -> str:
    out = ["# Achievements", "", f"{len(items)} achievements and {len(modules)} module trophies. All of them need evidence: validation tasks, exams, exercises or projects. Ticking learning points alone unlocks nothing.", "",
           "The dashboard shows the progress towards each achievement, the date when it was unlocked, and celebrates it once. An unlocked achievement stays unlocked.", ""]
    for group in dict.fromkeys(a["group"] for a in items):
        out += [f"## {group}", "", "| Badge | Achievement | Unlock criteria |", "|---|---|---|"]
        out += [f"| ![{a['name']}](../assets/icons/badges/{a['id']}.svg) | **{a['name']}**<br>{a['desc']} | {'<br>'.join('• ' + r for r in a['ruleText'])} |" for a in items if a["group"] == group]
        out += [""]
    out += ["## Module trophies", "", "A trophy is awarded when all completion criteria of the module are fulfilled.", "", "| Trophy | Module | Milestone |", "|---|---|---|"]
    out += [f"| ![Module {m['id']}](../assets/icons/trophies/module-{m['id']}.svg) | {m['id']} {m['title']} | {m['milestone']} |" for m in modules]
    out += ["", "## Overall trophy", "", "Complete all 20 modules and the capstone to receive the overall trophy **AI Engineer 2027**. It certifies nothing to third parties: it stands for work that you can show in your portfolio."]
    return "\n".join(out)


# --------------------------------------------------------------------------
# Curriculum map and documents
# --------------------------------------------------------------------------
def map_md(modules, path, projects, total) -> str:
    out = ["# Curriculum map", "", f"{total['modules']} modules, {total['submodules']} submodules, {total['topics']} topics and {total['microtopics']:,} learning points ({total['required_microtopics']:,} of them required).", "",
           "```mermaid", "flowchart LR", f"  S0[\"{path['origin']['title']}\"]"]
    out += [f"  S{i}[\"{s['title']}\"]" for i, s in enumerate(path["stages"], 1)]
    out += ["  " + " --> ".join(f"S{i}" for i in range(len(path["stages"]) + 1)), "```", ""]
    for s in path["stages"]:
        mods = [m for m in modules if m["stage"] == s["id"]]
        out += [f"## Stage: {s['title']}", "", f"{s['text']} **Outcome:** {s['outcome']}", "",
                "| Module | Submodules | Topics | Learning points | Required | Exam questions | Projects |", "|---|---|---|---|---|---|---|"]
        for m in mods:
            st = stats([m])
            related = ", ".join(p["id"] for p in projects if m["id"] in p["modules"]) or "–"
            out += [f"| [{m['id']} {m['title']}](curriculum/{file_name(m)}.md) | {st['submodules']} | {st['topics']} | {st['microtopics']} | {st['required_microtopics']} | {st['mcq']} | {related} |"]
        out += [""]
    out += ["## Dependencies", "", "| Module | Builds on |", "|---|---|"]
    for m in modules:
        refs = sorted({r for line in m["prereq"] for r in re.findall(r"\b(\d\d)\b", line) if r < m["id"]})
        out += [f"| {m['id']} {m['short']} | {', '.join(refs) or 'professional programming experience'} |"]
    out += ["", "## Projects in order", "", "| Project | Type | Level | Modules |", "|---|---|---|---|"]
    out += [f"| [{p['id']} {p['title']}](projects/{p['folder']}/README.md) | {p['kind']} | {p['level']} | {', '.join(p['modules'])} |" for p in projects]
    out += ["", "## All submodules", ""]
    for m in modules:
        out += [f"**{m['id']} {m['title']}:** " + " · ".join(s["title"] for s in m["subs"]), ""]
    return "\n".join(out)


def fill(text: str, values: dict) -> str:
    def sub(match):
        value = values[match.group(1)]
        return f"{value:,}" if isinstance(value, int) else str(value)
    return re.sub(r"\{\{(\w+)\}\}", sub, text)


# --------------------------------------------------------------------------
# Application
# --------------------------------------------------------------------------
def build_app(modules, path, projects, achievements, total) -> int:
    data = {
        "version": VERSION, "built": date.today().isoformat(), "totals": total, "labels": LABELS, "path": {"origin": path["origin"], "stages": path["stages"]},
        "modules": [{k: m[k] for k in ("id", "slug", "title", "short", "stage", "badge", "summary", "milestone", "objectives", "prereq", "exercises", "reuse", "extend", "depth", "mcq", "interview")} |
                    {"subs": m["subs"], "practice": [{k: v for k, v in p.items() if v} for p in m["practice"]]} for m in modules],
        "projects": projects, "achievements": achievements,
        "diagrams": {f.stem: f.read_text(encoding="utf-8") for f in sorted((CONTENT / "diagrams").glob("*.svg"))},
    }
    css = (ASSETS / "styles" / "app.css").read_text(encoding="utf-8")
    for font in sorted((ASSETS / "fonts").glob("*.woff2")):
        css = css.replace(f"url(../fonts/{font.name})", f"url(data:font/woff2;base64,{base64.b64encode(font.read_bytes()).decode()})")
    if "../fonts/" in css:
        raise SystemExit("a font that app.css uses is missing in assets/fonts")
    for image in sorted((ASSETS / "icons").glob("*.png")):
        css = css.replace(f"url(../icons/{image.name})", f"url(data:image/png;base64,{base64.b64encode(image.read_bytes()).decode()})")
    if "../icons/" in css:
        raise SystemExit("an image that app.css uses is missing in assets/icons")
    js = "\n".join((ASSETS / "scripts" / name).read_text(encoding="utf-8") for name in ("core.js", "markdown.js", "views.js", "app.js"))
    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    favicon = base64.b64encode((ASSETS / "icons" / "logo.svg").read_bytes()).decode()
    page = (ASSETS / "index.template.html").read_text(encoding="utf-8")
    for marker, content in (("/*{{CSS}}*/", css), ("{{FAVICON}}", favicon), ("{{DATA}}", blob), ("/*{{JS}}*/", js)):
        before, after = page.split(marker)
        page = before + content + after
    write("index.html", page)
    return len(page.encode())


def main() -> int:
    modules = load_modules()
    problems = [e for m in modules for e in lint_module(m)]
    if problems:
        print("\n".join(problems))
        return 1
    path = json.loads((CONTENT / "path.json").read_text(encoding="utf-8"))
    stages = {s["id"]: s for s in path["stages"]}
    projects = load_projects(path)
    for folder in ("curriculum", "assessments/mcq", "assessments/interview", "assessments/coding", "assessments/answer-keys/mcq", "assessments/answer-keys/interview",
                   "assessments/answer-keys/coding", "assessments/answer-keys/validation", "assets/icons/badges", "assets/icons/trophies"):
        shutil.rmtree(ROOT / folder, ignore_errors=True)
    for m in modules:
        name = file_name(m)
        write(f"curriculum/{name}.md", curriculum_md(m, stages[m["stage"]], projects))
        write(f"assessments/answer-keys/validation/{name}.md", validation_md(m))
        for kind, maker in (("mcq", mcq_md), ("interview", interview_md), ("coding", coding_md)):
            ask, key = maker(m)
            write(f"assessments/{kind}/{name}.md", ask)
            write(f"assessments/answer-keys/{kind}/{name}.md", key)
        exercise_files(m)
        write(f"assets/icons/trophies/module-{m['id']}.svg", trophy_svg(m["id"], m["short"]))
    achievements = json.loads((CONTENT / "achievements.json").read_text(encoding="utf-8"))
    by_mod, by_project = {m["id"]: m for m in modules}, {p["id"]: p for p in projects}
    for a in achievements:
        a["ruleText"] = [rule_text(r, by_mod, by_project) for r in a["rules"]]
        write(f"assets/icons/badges/{a['id']}.svg", badge_svg(a["glyph"], a["name"]))
    emblem = base64.b64encode((ASSETS / "icons" / "brand-emblem.png").read_bytes()).decode()  # Deenlution logo emblem, for the favicon
    write("assets/icons/logo.svg", f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" role="img" aria-label="Deenlution">'
          f'<image width="128" height="128" href="data:image/png;base64,{emblem}"/></svg>')
    write("achievements/ACHIEVEMENTS.md", achievements_md(achievements, modules))
    total = {**stats(modules), "projects": len(projects), "achievements": len(achievements), "trophies": len(modules)}
    write("CURRICULUM-MAP.md", map_md(modules, path, projects, total))
    values = {**total, "version": VERSION, "date": date.today().isoformat()}
    for source in sorted((CONTENT / "docs").rglob("*.md")):
        write(source.relative_to(CONTENT / "docs").as_posix(), fill(source.read_text(encoding="utf-8"), values))
    size = build_app(modules, path, projects, achievements, total)
    (CONTENT / "totals.json").write_text(json.dumps(total, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(total, indent=1))
    print(f"{len(written)} files written, index.html is {size / 1e6:.2f} MB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
