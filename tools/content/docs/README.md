# AI Engineer Roadmap 2027

**Deenlution — Learn. Build. Evolve.**

A complete learning and skill-validation system that takes a software engineer from Python to production AI engineering. You use any sources you like to learn. This roadmap tells you exactly *what* to learn, checks whether you can do it, and gives you projects that prove it.

Senior Software Engineer → Python Developer → Data & ML Engineer → Deep Learning Engineer → LLM Engineer → AI Application Engineer → Production AI Engineer

## Start

1. Unpack the archive into a folder that you keep. On Windows, choose a folder with a short path, for example `C:\learn`.
2. Open `index.html` with a double click. It works without installation, server or internet connection.
3. Read [START-HERE.md](START-HERE.md). It takes ten minutes.

`index.html` is one self-contained file. You can also host it on any static web host. Every visitor then has their own progress in their own browser.

## What is inside

| Content | Amount |
|---|---|
| Modules | {{modules}} |
| Submodules | {{submodules}} |
| Topic groups | {{topics}} |
| Individual learning points with their own checkbox | {{microtopics}} ({{required_microtopics}} required, the others are advanced or optional) |
| Validation tasks with answers | {{validations}} |
| Multiple-choice questions with an explanation for every option | {{mcq}} |
| Interview questions with short answer, detailed answer, follow-ups and scenario | {{interview}} |
| Practical exercises | {{practice}}, including {{coding}} coding challenges with tests and executed reference solutions |
| Projects with data, expected results and validation scripts | {{projects}} |
| Achievements and module trophies | {{achievements}} and {{trophies}} |

## Folders

| Path | Content |
|---|---|
| `index.html` | Interactive dashboard: roadmap, exams, exercises, projects, achievements, journal, backup |
| [CURRICULUM-MAP.md](CURRICULUM-MAP.md) | Overview of all modules, dependencies and projects |
| [LEARNING-GUIDE.md](LEARNING-GUIDE.md) | How to learn, validate, revise and share the journey |
| `curriculum/` | One file per module: objectives, prerequisites, topic hierarchy, validation tasks, completion criteria |
| `assessments/mcq/`, `interview/`, `coding/` | Questions and tasks without answers |
| `assessments/coding/exercises/` | Runnable folders with starter code, tests and expected output |
| `assessments/answer-keys/` | Answers, explanations, solutions and reference code for projects |
| `projects/` | 15 projects with briefs, data, expected results and validation scripts |
| [achievements/ACHIEVEMENTS.md](achievements/ACHIEVEMENTS.md) | All achievements with their unlock criteria |
| `templates/` | Learning notes, project report, assessment review, weekly reflection |
| `exports/` | A place for your backup files |
| `assets/` | Styles, scripts, fonts and icons from which `index.html` is built |
| `tools/` | Content sources, generator and test programs, see [tools/README.md](tools/README.md) |
| [QA-REPORT.md](QA-REPORT.md) | What was checked, how, and with which result |

## Your progress and your data

- Progress is stored in the local storage of **your browser on your device**. Nothing is sent to a server.
- It does **not** synchronise between devices or browsers, and deleting the browser data deletes it.
- Use *Data & settings → Download a full backup* regularly. Restore the file on another device to move your progress.
- If you move `index.html` to another folder or another address, the browser may treat it as a new page. Download a backup first and restore it afterwards.

## Programming exercises

The dashboard needs nothing. For the exercises you need Python 3.12 or newer:

```text
python -m venv .venv
.venv\Scripts\activate            (Windows)
source .venv/bin/activate         (macOS and Linux)
pip install pytest numpy pandas scikit-learn pydantic fastapi httpx torch
cd assessments/coding/exercises/01-python/p01_tuple_records
python -m pytest
```

Install only what you need: each exercise names its extra packages. PyTorch is used from Module 05 on.

## Principles

- **Evidence instead of clicks.** A module is complete when all required points are learned, the validation tasks are confirmed, the exam is passed, and exercises and interview answers are done. There is no checkbox for a whole module.
- **No deadline.** Three months or two years are both fine.
- **No external links.** You choose your sources: documentation, videos, courses, AI assistants, experiments.
- **Honest limits.** The roadmap is not a certificate and guarantees no job. The proof is your portfolio. Tools change quickly, so check the current documentation of every product before you decide something important.

## For your own version

You may adapt the content in `tools/content/` and run `python tools/build.py`. Choose a licence for your version before you publish it. The fonts in `assets/fonts/` are covered by the SIL Open Font License, and their licence files must stay with them.

Version {{version}}, {{date}}. Changes are listed in [CHANGELOG.md](CHANGELOG.md).
