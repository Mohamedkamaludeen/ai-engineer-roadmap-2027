# Tools for your own version

Everything in `curriculum/`, `assessments/` (except `answer-keys/projects/`), `achievements/`, `assets/icons/`, the Markdown files in the main folder and `index.html` is generated. Change the sources and build again.

| File | Purpose | Needs |
|---|---|---|
| `build.py` | Checks the content and generates all files | Python 3.12 |
| `contentlib.py` | Reads the content format, with strict rules | Python 3.12 |
| `verify_exercises.py` | Runs all reference solutions and records their real output | pytest, numpy, pandas, scikit-learn, pydantic, fastapi, httpx, torch |
| `audit_coverage.py` | Checks that all topics of the original brief are included | Python 3.12 |
| `make_project_assets.py` | Creates the data of projects 01 to 04, 06 and 12 again | numpy, pandas, scikit-learn |
| `render_diagrams.mjs` | Draws the diagrams of the project briefs for the dashboard | Node.js, mermaid, playwright-core |
| `qa_browser.mjs` | Tests `index.html` in Edge or Chrome | Node.js, playwright-core |
| `package.py` | Checks the generated files, writes `QA-REPORT.md` and creates the ZIP archive | Python 3.12, and for the exercise check the packages of `verify_exercises.py` |

Typical order: change content → `python tools/verify_exercises.py` (if you changed exercises) → `python tools/build.py` → `node tools/qa_browser.mjs tools/qa-browser.json` → `python tools/package.py`.

## Content format

`content/curriculum/NN.txt`
```text
@id 09
@title Embeddings, Vector Databases and RAG
@objectives
- one objective per line
## Submodule
> why it matters
### Topic | C
first learning point; second learning point; an advanced point ~A
v explain | question :: expected answer
v do | task :: expected result
```
Labels: `C` Core, `I` Important, `P` Prerequisite, `A` Advanced, `O` Optional. `~A` overrides the label of the topic for one point.

`content/mcq/NN.txt`
```text
? i 3 | question text (b, i or a = difficulty; 3 = number of the submodule)
+ correct option :: why it is correct
- wrong option :: why it is wrong
- wrong option :: why it is wrong
- wrong option :: why it is wrong
= explanation
```
Each question has four options. More than one may be correct.

`content/interview/NN.txt` uses `Q`, `S` (short answer), `D` (details), `F` (follow-up questions, separated by ` | `) and `R` (scenario).

`content/practice/NN.txt` starts each task with `=== kind | difficulty | submodule | title`. Kinds: `code`, `debug`, `predict`, `scenario`, `design`, `implement`. Fields start with `@`, for example `@problem`, `@starter`, `@solution`, `@tests`, `@demo`, `@criteria`.

`content/achievements.json` contains the unlock rules, `content/path.json` the stages and projects, `content/docs/` the guides. Names in double braces, such as microtopics or mcq, are replaced with the real numbers.

## Identifiers and saved progress

Progress refers to identifiers made from the names, for example `09.document-ingestion.chunking.chunk-size`. Adding and moving learning points is safe. Renaming one resets the progress for this point.
