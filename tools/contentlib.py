"""Parsers for the plain-text content sources in tools/content/.

Every Markdown file, answer key and the interactive app are generated from these
sources, so a correction made once appears everywhere.

Formats are documented in tools/README.md.
"""
from __future__ import annotations

import json
import re
import unicodedata
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
CONTENT = TOOLS / "content"

NL = chr(10)
LABELS = {
    "C": "Core",
    "I": "Important",
    "A": "Advanced",
    "O": "Optional",
    "P": "Prerequisite",
}
REQUIRED_LABELS = {"C", "I", "P"}
DIFFICULTY = {"b": "Beginner", "i": "Intermediate", "a": "Advanced"}
CHECK_KINDS = {"explain": "Explain", "do": "Do", "apply": "Apply"}
PRACTICE_KINDS = {
    "code": "Coding challenge",
    "debug": "Debugging exercise",
    "predict": "Output prediction",
    "scenario": "Scenario",
    "design": "Design decision",
    "implement": "Implementation task",
}


class ContentError(Exception):
    pass


def slugify(text: str) -> str:
    text = text.replace("*args", "star-args").replace("**kwargs", "star-kwargs")
    text = text.replace("C++", "cpp").replace("&", " and ").replace("@", "at ")
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    text = re.sub(r"[^a-zA-Z0-9]+", "-", text).strip("-").lower()
    return text[:64].rstrip("-") or "item"


def short_slug(title: str, limit: int = 20) -> str:
    """Folder name of an exercise. Short, because Windows limits the length of a complete path."""
    words, out = slugify(title).split("-"), ""
    for word in words:
        if out and len(out) + 1 + len(word) > limit:
            break
        out = f"{out}_{word}" if out else word
    return re.sub(r"(_(a|an|the|of|and|to|with|from|for|in|on|that))+$", "", out)


def with_demo(body: str, demo: str) -> str:
    """Append a demo under a main guard, leaving triple-quoted text untouched."""
    out, inside = [], False
    for line in demo.splitlines():
        out.append(line if inside or not line.strip() else "    " + line)
        if line.count('"' * 3) % 2:
            inside = not inside
    guard = 'if __name__ == "__main__":'
    return NL.join([body.rstrip(), "", "", guard, *out, ""])


def uniq(base: str, seen: set[str]) -> str:
    name, n = base, 2
    while name in seen:
        name = f"{base}-{n}"
        n += 1
    seen.add(name)
    return name


# --------------------------------------------------------------------------
# Curriculum
# --------------------------------------------------------------------------
def parse_curriculum(path: Path) -> dict:
    mod: dict = {
        "objectives": [], "prereq": [], "exercises": [], "reuse": [], "extend": [],
        "depth": [], "subs": [],
    }
    list_key = None
    sub = topic = None
    subs_seen: set[str] = set()
    topics_seen: set[str] = set()
    micro_seen: set[str] = set()

    for n, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.rstrip()
        where = f"{path.name}:{n}"
        if not line.strip():
            continue
        if line.startswith("@"):
            key, _, value = line[1:].partition(" ")
            if key in ("objectives", "prereq", "exercises", "reuse", "extend", "depth"):
                list_key = key
            else:
                mod[key] = value.strip()
                list_key = None
            continue
        if line.startswith("## "):
            list_key = None
            title = line[3:].strip()
            sid = uniq(slugify(title), subs_seen)
            sub = {"id": f"{mod['id']}.{sid}", "title": title, "why": "", "topics": []}
            mod["subs"].append(sub)
            topics_seen, topic = set(), None
            continue
        if line.startswith("### "):
            if sub is None:
                raise ContentError(f"{where}: topic before submodule")
            title, _, label = line[4:].rpartition("|")
            title, label = title.strip(), label.strip()
            if label not in LABELS:
                raise ContentError(f"{where}: bad label {label!r}")
            tid = uniq(slugify(title), topics_seen)
            topic = {"id": f"{sub['id']}.{tid}", "title": title, "label": label,
                     "micro": [], "checks": []}
            sub["topics"].append(topic)
            micro_seen = set()
            continue
        if line.startswith("> "):
            if sub is None:
                raise ContentError(f"{where}: note before submodule")
            sub["why"] = (sub["why"] + " " + line[2:].strip()).strip()
            continue
        if list_key and line.startswith("- "):
            mod[list_key].append(line[2:].strip())
            continue
        if line.startswith("v "):
            m = re.match(r"v (\w+) \| (.+?) :: (.+)$", line)
            if not m or m.group(1) not in CHECK_KINDS:
                raise ContentError(f"{where}: bad validation line: {line[:80]}")
            topic["checks"].append({
                "id": f"{topic['id']}#{len(topic['checks']) + 1}",
                "kind": m.group(1), "q": m.group(2).strip(), "a": m.group(3).strip(),
            })
            continue
        if topic is None:
            raise ContentError(f"{where}: unexpected line {line[:80]!r}")
        for item in line.split("; "):
            item = item.strip().rstrip(";").strip()
            if not item:
                continue
            label = topic["label"]
            m = re.search(r"\s~([CIAOP])$", item)
            if m:
                label, item = m.group(1), item[: m.start()].strip()
            kid = uniq(slugify(item), micro_seen)
            topic["micro"].append({"id": f"{topic['id']}.{kid}", "t": item, "l": label})
    return mod


# --------------------------------------------------------------------------
# MCQ
# --------------------------------------------------------------------------
def parse_mcq(path: Path, module_id: str) -> list[dict]:
    out: list[dict] = []
    cur: dict | None = None
    mode = None
    for n, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.rstrip()
        where = f"{path.name}:{n}"
        in_code = cur is not None and mode == "code"
        if in_code:
            cur["q"] += "\n" + raw.rstrip()
            if line.strip() == "```":
                mode = "q"
            continue
        if line.startswith("? "):
            m = re.match(r"\? ([bia]) (\d+) \| (.+)$", line)
            if not m:
                raise ContentError(f"{where}: bad question header")
            cur = {"id": f"{module_id}.q{len(out) + 1:02d}", "d": m.group(1),
                   "s": int(m.group(2)), "q": m.group(3).strip(), "o": [], "e": ""}
            out.append(cur)
            mode = "q"
            continue
        if not line.strip():
            continue
        if cur is None:
            raise ContentError(f"{where}: text before first question")
        if line.startswith("```"):
            cur["q"] += "\n" + line
            mode = "code"
            continue
        if line.startswith(("+ ", "- ")):
            text, sep, why = line[2:].partition(" :: ")
            if not sep:
                raise ContentError(f"{where}: option without rationale")
            cur["o"].append({"t": text.strip(), "ok": line[0] == "+", "why": why.strip()})
            mode = "o"
            continue
        if line.startswith("= "):
            cur["e"] = line[2:].strip()
            continue
        raise ContentError(f"{where}: unexpected line {line[:80]!r}")
    return out


# --------------------------------------------------------------------------
# Interview
# --------------------------------------------------------------------------
def parse_interview(path: Path, module_id: str) -> list[dict]:
    out: list[dict] = []
    cur: dict | None = None
    for n, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.rstrip()
        where = f"{path.name}:{n}"
        if not line.strip():
            continue
        if line.startswith("Q "):
            m = re.match(r"Q ([bia]) (\d+) \| (.+)$", line)
            if not m:
                raise ContentError(f"{where}: bad interview header")
            cur = {"id": f"{module_id}.i{len(out) + 1:02d}", "d": m.group(1),
                   "s": int(m.group(2)), "q": m.group(3).strip(),
                   "short": "", "detail": "", "follow": [], "scenario": ""}
            out.append(cur)
            continue
        tag, _, text = line.partition(" ")
        text = text.strip()
        if tag == "S":
            cur["short"] = text
        elif tag == "D":
            cur["detail"] = (cur["detail"] + "\n\n" + text).strip()
        elif tag == "F":
            cur["follow"] += [t.strip() for t in text.split(" | ") if t.strip()]
        elif tag == "R":
            cur["scenario"] = text
        else:
            raise ContentError(f"{where}: unexpected line {line[:80]!r}")
    return out


# --------------------------------------------------------------------------
# Practical
# --------------------------------------------------------------------------
PRACTICE_FIELDS = {
    "problem", "input", "constraints", "starter", "solution", "tests", "demo",
    "edge", "explain", "criteria", "code", "output", "expect", "needs",
}
PRACTICE_LISTS = {"constraints", "edge", "criteria"}


def parse_practice(path: Path, module_id: str) -> list[dict]:
    out: list[dict] = []
    cur: dict | None = None
    field = None
    buf: list[str] = []

    def flush():
        nonlocal buf, field
        if cur is not None and field:
            text = "\n".join(buf).strip("\n")
            if field in PRACTICE_LISTS:
                cur[field] = [ln[2:].strip() for ln in text.splitlines() if ln.startswith("- ")]
            else:
                cur[field] = text.strip() if field not in ("starter", "solution", "tests", "demo", "code") else text.rstrip()
        buf, field = [], None

    for n, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        where = f"{path.name}:{n}"
        if raw.startswith("=== "):
            flush()
            m = re.match(r"=== (\w+) \| ([bia]) \| (\d+) \| (.+)$", raw)
            if not m or m.group(1) not in PRACTICE_KINDS:
                raise ContentError(f"{where}: bad practice header {raw!r}")
            num = len(out) + 1
            title = m.group(4).strip()
            cur = {"id": f"{module_id}.p{num:02d}", "kind": m.group(1), "d": m.group(2),
                   "s": int(m.group(3)), "title": title, "slug": f"p{num:02d}_{short_slug(title)}"}
            out.append(cur)
            continue
        m = re.match(r"^@(\w+)(?:\s+(.*))?$", raw)
        if m and m.group(1) in PRACTICE_FIELDS:
            flush()
            field = m.group(1)
            if m.group(2):
                buf.append(m.group(2))
            continue
        if cur is None:
            if raw.strip():
                raise ContentError(f"{where}: text before first exercise")
            continue
        buf.append(raw)
    flush()
    return out


# --------------------------------------------------------------------------
# Load everything
# --------------------------------------------------------------------------
def load_modules(only: list[str] | None = None) -> list[dict]:
    modules = []
    outputs_file = CONTENT / "verified-outputs.json"
    outputs = json.loads(outputs_file.read_text(encoding="utf-8")) if outputs_file.exists() else {}
    for path in sorted((CONTENT / "curriculum").glob("*.txt")):
        mid = path.stem[:2]
        if only and mid not in only:
            continue
        mod = parse_curriculum(path)
        if mod["id"] != mid:
            raise ContentError(f"{path.name}: id mismatch")
        for kind, parser in (("mcq", parse_mcq), ("interview", parse_interview), ("practice", parse_practice)):
            f = CONTENT / kind / f"{mid}.txt"
            mod[kind] = parser(f, mid) if f.exists() else []
        for p in mod["practice"]:
            if p["id"] in outputs:
                p["output"] = outputs[p["id"]]
        modules.append(mod)
    return modules


def lint_module(mod: dict) -> list[str]:
    errs: list[str] = []
    mid = mod["id"]

    def need(cond, msg):
        if not cond:
            errs.append(f"[{mid}] {msg}")

    for key in ("slug", "title", "short", "stage", "badge", "summary", "milestone"):
        need(mod.get(key), f"missing @{key}")
    for key in ("objectives", "prereq", "exercises", "reuse", "extend"):
        need(len(mod[key]) >= 2 or key in ("prereq", "reuse", "extend") and mod[key], f"thin @{key}")
    need(len(mod["subs"]) >= 5, f"only {len(mod['subs'])} submodules")
    for s in mod["subs"]:
        need(s["why"], f"{s['title']}: no rationale")
        need(len(s["topics"]) >= 1, f"{s['title']}: no topics")
        for t in s["topics"]:
            need(len(t["micro"]) >= 3, f"{t['id']}: only {len(t['micro'])} microtopics")
            need(len(t["checks"]) >= 2, f"{t['id']}: only {len(t['checks'])} validations")
            kinds = {c["kind"] for c in t["checks"]}
            need("explain" in kinds and kinds & {"do", "apply"}, f"{t['id']}: needs explain + do/apply")
    nsubs = len(mod["subs"])
    need(len(mod["mcq"]) >= 15, f"only {len(mod['mcq'])} MCQs")
    seen_q = set()
    for q in mod["mcq"]:
        need(len(q["o"]) == 4, f"{q['id']}: {len(q['o'])} options")
        need(any(o["ok"] for o in q["o"]), f"{q['id']}: no correct option")
        need(not all(o["ok"] for o in q["o"]), f"{q['id']}: all correct")
        need(q["e"], f"{q['id']}: no explanation")
        need(1 <= q["s"] <= nsubs, f"{q['id']}: submodule {q['s']} out of range")
        need(q["q"] not in seen_q, f"{q['id']}: duplicate question")
        seen_q.add(q["q"])
    diffs = {q["d"] for q in mod["mcq"]}
    need(diffs == {"b", "i", "a"}, f"MCQ difficulties {diffs}")
    need(len(mod["interview"]) >= 10, f"only {len(mod['interview'])} interview questions")
    for q in mod["interview"]:
        for k in ("short", "detail", "follow", "scenario"):
            need(q[k], f"{q['id']}: missing {k}")
        need(1 <= q["s"] <= nsubs, f"{q['id']}: submodule out of range")
    kinds = [p["kind"] for p in mod["practice"]]
    need(len(kinds) >= 6, f"only {len(kinds)} practical tasks")
    for p in mod["practice"]:
        need(p.get("problem"), f"{p['id']}: no problem")
        need(p.get("explain"), f"{p['id']}: no explanation")
        need(p.get("criteria"), f"{p['id']}: no criteria")
        need(1 <= p["s"] <= nsubs, f"{p['id']}: submodule out of range")
        if p["kind"] == "code":
            for k in ("input", "constraints", "starter", "solution", "tests", "demo", "edge"):
                need(p.get(k), f"{p['id']}: code exercise missing {k}")
            need(p.get("output"), f"{p['id']}: no verified output")
        elif p["kind"] == "predict":
            need(p.get("code"), f"{p['id']}: no code")
            need(p.get("output"), f"{p['id']}: no verified output")
        elif p["kind"] == "debug":
            need(p.get("code") and p.get("solution"), f"{p['id']}: debug needs code + solution")
        else:
            need(p.get("solution") and p.get("expect"), f"{p['id']}: needs expect + solution")
    blob = json.dumps(mod, ensure_ascii=False)
    for url in re.findall(r"https?://[^\s\"'<>)]*", blob):
        if len(url) > 8 and not re.search(r"example|localhost|127\.0\.0\.1|^https?:///", url):
            errs.append(f"[{mid}] external link: {url}")
    for pat in (r"TODO", r"TBD", r"lorem ipsum", r"placeholder text"):
        m = re.search(pat, blob, re.I)
        if m:
            errs.append(f"[{mid}] forbidden pattern {pat}: {blob[max(0, m.start() - 40): m.end() + 40]}")
    return errs


def stats(modules: list[dict]) -> dict:
    subs = [s for m in modules for s in m["subs"]]
    topics = [t for s in subs for t in s["topics"]]
    micro = [k for t in topics for k in t["micro"]]
    practice = [p for m in modules for p in m["practice"]]
    return {
        "modules": len(modules),
        "submodules": len(subs),
        "topics": len(topics),
        "microtopics": len(micro),
        "required_microtopics": sum(k["l"] in REQUIRED_LABELS for k in micro),
        "validations": sum(len(t["checks"]) for t in topics),
        "mcq": sum(len(m["mcq"]) for m in modules),
        "interview": sum(len(m["interview"]) for m in modules),
        "practice": len(practice),
        "coding": sum(p["kind"] == "code" for p in practice),
    }


if __name__ == "__main__":
    import sys
    only = sys.argv[1:] or None
    mods = load_modules(only)
    problems = [e for m in mods for e in lint_module(m)]
    for m in mods:
        print(m["id"], m["slug"], stats([m]))
    print("TOTAL", stats(mods))
    print(f"{len(problems)} problem(s)")
    for e in problems[:80]:
        print(" ", e)
