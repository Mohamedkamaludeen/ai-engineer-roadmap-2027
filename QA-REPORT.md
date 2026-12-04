# Quality assurance report

Created on 2026-12-02 by `tools/package.py`. **163 of 163 checks passed.**

## Summary

| Content | Number |
|---|---|
| Modules | 20 |
| Submodules | 137 |
| Topic groups | 286 |
| Individual learning topics (learning points with a checkbox) | 3,141 |
| of these required (Core, Important, Prerequisite) | 2,971 |
| Validation tasks with expected answers | 581 |
| Multiple-choice questions | 377 |
| Interview questions | 201 |
| Coding exercises with tests | 60 |
| All practical exercises | 160 (60 coding, 20 debugging, 20 output prediction, 20 implementation, 20 scenario, 20 design) |
| Projects | 15 (8 small, 3 substantial, 4 flagship including the capstone) |
| Achievements | 30, plus 20 module trophies |
| Files in the archive | 698 |

## Requested checks

| No. | Check | Result | Based on |
|---|---|---|---|
| 1 | Every module is present | passed | 11 individual checks |
| 2 | The HTML opens locally | passed | 2 individual checks |
| 3 | All navigation works | passed | 12 individual checks |
| 4 | Checkboxes work | passed | 3 individual checks |
| 5 | Progress persists after refresh | passed | 3 individual checks |
| 6 | Progress export and import | passed | 5 individual checks |
| 7 | Topic search and filters | passed | 6 individual checks |
| 8 | Assessments and answer explanations | passed | 4 individual checks |
| 9 | Project instructions and validation files | passed | 5 individual checks |
| 10 | Achievement unlock conditions | passed | 3 individual checks |
| 11 | Responsive layout | passed | 2 individual checks |
| 12 | No broken links or missing assets | passed | 2 individual checks |
| 13 | The ZIP contains all generated files | passed | 1 individual checks |
| 14 | No placeholder sections remain | passed | 2 individual checks |
| 15 | Logical progression from Python to production | passed | 1 individual checks |

## How the checks were done

- **Exercises:** every solution was taken from the published answer key, inserted into a copy of the shipped exercise folder, tested with pytest, and its printed output was compared with the expected output.
- **Dashboard:** an automated test opened `index.html` from disk in Microsoft Edge and in Google Chrome, visited all pages, and operated checkboxes, exams, projects, backup and settings like a learner. Browser restarts, blocked storage, damaged backup files and six screen widths are included.
- **Projects:** this script runs the reference solutions of 01, 02 and 09 against their validation scripts. During development, the reference solutions of 03 and 13 also passed their checks against running servers, and the validation scripts of the other projects were tested with correct and with deliberately wrong results.
- **Coverage:** the topics from the original brief were searched as learning points in the module to which they belong.

## Limits of this report

- The questions and explanations were written and reviewed with care, but not by an independent expert panel. Please report errors and correct them in `tools/content/`.
- The limits of Projects 07, 08 (answers, citations, abstention), 12 and 15 are targets set by the author. They were not measured with a specific language model.
- The validation scripts for Projects 14 and 15 check a deployed system and your evidence. They were tested with a simulated server and example files, not with a real cloud deployment.
- The dashboard was tested in Microsoft Edge and Google Chrome on Windows. Firefox and Safari use the same web standards, but were not part of the test.
- Tools, models and cloud services change. Names and features reflect the knowledge at the time of writing.

## All results

### Structure

| Check | Result |
|---|---|
| 20 modules | passed |
| `curriculum/` has a file for each of the 20 modules | passed |
| `assessments/mcq/` has a file for each of the 20 modules | passed |
| `assessments/interview/` has a file for each of the 20 modules | passed |
| `assessments/coding/` has a file for each of the 20 modules | passed |
| `assessments/answer-keys/mcq/` has a file for each of the 20 modules | passed |
| `assessments/answer-keys/interview/` has a file for each of the 20 modules | passed |
| `assessments/answer-keys/coding/` has a file for each of the 20 modules | passed |
| `assessments/answer-keys/validation/` has a file for each of the 20 modules | passed |
| `index.html` exists | passed |
| `README.md` exists | passed |
| `START-HERE.md` exists | passed |
| `LEARNING-GUIDE.md` exists | passed |
| `CURRICULUM-MAP.md` exists | passed |
| `CHANGELOG.md` exists | passed |
| `achievements/ACHIEVEMENTS.md` exists | passed |
| `exports/README.md` exists | passed |
| `templates/learning-notes.md` exists | passed |
| `templates/project-report.md` exists | passed |
| `templates/assessment-review.md` exists | passed |
| `templates/weekly-reflection.md` exists | passed |
| No empty files | passed |
| Paths are short enough for Windows (at most 125 characters, which leaves 135 for the folder that contains the roadmap) | passed |
| No empty folders | passed |

### Text

| Check | Result |
|---|---|
| All links and file references in the Markdown files lead to existing files | passed |
| No external links in the learning content | passed |
| No unfinished or placeholder sections | passed |
| `index.html` loads no external file | passed |

### Curriculum

| Check | Result |
|---|---|
| All 703 topics named in the brief exist as learning points | passed |
| Each of the 286 topics has validation tasks with an expected answer | passed |
| Each module has at least 15 multiple-choice questions with four options and a reason for each option | passed |
| Each module has questions of all three difficulty levels | passed |
| Each module has at least 10 interview questions with short answer, details, follow-ups and scenario | passed |
| Each module has coding, debugging, output prediction, implementation, scenario and design tasks | passed |
| No question text appears twice, except the two-part 'What is printed' tasks with different code | passed |
| The length of an option does not reveal the answer (the correct option is the longest in at most 35% of the questions) | passed |
| Modules depend only on earlier modules, from Python to production | passed |

### Projects

| Check | Result |
|---|---|
| 15 project folders | passed |
| Each brief contains all 15 required sections, skill level, skills and prerequisites | passed |
| The weights of each rubric sum to 100 | passed |
| Each project has a validation script | passed |
| Project 01: the reference solution passes the validation script | passed |
| Project 02: the reference solution reproduces all findings | passed |
| Project 09: the reference solution reproduces all metrics | passed |

### Exercises

| Check | Result |
|---|---|
| All exercise files are valid Python | passed |
| The solutions from the answer keys pass the shipped tests of all 79 tested exercises | passed |
| All 60 coding solutions print exactly the shipped expected output | passed |
| Starter code and faulty programs do not pass the tests before they are solved | passed |

### Browser: Opening

| Check | Result |
|---|---|
| The page opens from disk | passed |
| Brand and slogan are visible | passed |
| The dashboard shows 20 module cards | passed |
| A new learner starts at 0 | passed |
| The dashboard shows "total modules" | passed |
| The dashboard shows "total topics" | passed |
| The dashboard shows "completed topics" | passed |
| The dashboard shows "remaining topics" | passed |
| The dashboard shows "overall progress" | passed |
| The dashboard shows "modules completed" | passed |
| The dashboard shows "exams passed" | passed |
| The dashboard shows "projects completed" | passed |
| The dashboard shows "achievements" | passed |
| No streak is shown without activity | passed |
| The first recommendation is Module 01 | passed |

### Browser: Navigation

| Check | Result |
|---|---|
| All 291 pages render | passed |
| No dead internal links | passed |
| Main menu: Roadmap | passed |
| Main menu: Assessments | passed |
| Main menu: Practice | passed |
| Main menu: Interview | passed |
| Main menu: Projects | passed |
| Main menu: Achievements | passed |
| Main menu: Journal | passed |
| Main menu: Data & settings | passed |
| Main menu: Dashboard | passed |

### Browser: Checkboxes and progress

| Check | Result |
|---|---|
| A deep link opens the topic | passed |
| A learning point can be completed | passed |
| Submodule, criteria and menu are updated | passed |
| Completion can be undone | passed |
| Undo also removes the activity | passed |
| There is no checkbox for a module or submodule | passed |
| The rest of one topic can be marked | passed |
| This can be undone with one click | passed |
| The validation answer can be opened | passed |
| A validation task can be confirmed | passed |
| A topic can be marked for revision | passed |
| Notes are saved | passed |

### Browser: Search and filters

| Check | Result |
|---|---|
| The tree has 6 stages and 20 modules | passed |
| Modules and submodules open step by step | passed |
| Search finds a learning point | passed |
| Points can be completed inside the search result | passed |
| An empty result is explained | passed |
| Filter: completed | passed |
| Filter: incomplete | passed |
| Filter: needs revision | passed |
| Filter: label | passed |
| Expand all | passed |
| Collapse all | passed |
| Global search opens a topic | passed |

### Browser: Persistence

| Check | Result |
|---|---|
| Progress survives a refresh | passed |
| Progress survives a browser restart | passed |
| Notes are shown as text and never run as HTML | passed |

### Browser: Exams

| Check | Result |
|---|---|
| An exam has 15 questions | passed |
| An unfinished exam survives a refresh | passed |
| A failed exam shows 0% and "not passed" | passed |
| Every question has an explanation | passed |
| Weak parts are listed | passed |
| Weak topics can be marked for revision | passed |
| A repeated exam is arranged in a new way | passed |
| A correct exam is passed with 100% | passed |
| "Full Marks" and "Second Attempt" are unlocked with a celebration | passed |
| The passing score can be changed | passed |
| The mixed review has 20 questions | passed |
| An exam can be discarded | passed |
| Answers of all 377 questions are judged correctly | passed |

### Browser: Practice and interview

| Check | Result |
|---|---|
| A correct output is recognised | passed |
| A wrong line is shown | passed |
| Completion needs all criteria | passed |
| An exercise can be completed | passed |
| Solution and explanation can be opened | passed |
| Exercises can be filtered | passed |
| An interview answer can be rated | passed |

### Browser: Completion rules and achievements

| Check | Result |
|---|---|
| Ticking all 3,141 points completes no module | passed |
| Ticking all 3,141 points unlocks no achievement | passed |
| Each module is complete exactly when all criteria are fulfilled | passed |
| All 30 achievements can be unlocked | passed |
| All 20 trophies, 100% and the final message appear | passed |
| Nothing is celebrated twice | passed |
| Finishing a project by hand unlocks "Python Problem Solver" | passed |
| The celebration names the project | passed |
| Several celebrations appear one after the other | passed |
| A rating below the minimum reopens the project | passed |
| Achievements show date, criteria and progress | passed |

### Browser: Journal

| Check | Result |
|---|---|
| An entry can be saved | passed |
| An entry can be edited | passed |
| A deleted entry can be brought back | passed |

### Browser: Backup, import, restore and reset

| Check | Result |
|---|---|
| The page explains that progress does not synchronise | passed |
| The progress export contains no notes and no journal | passed |
| Reset needs a typed confirmation | passed |
| Reset deletes the progress | passed |
| A backup restores everything | passed |
| Merging keeps the progress of both sides | passed |
| Restore points are listed | passed |
| A restore point brings the earlier state back | passed |
| Bad.json is refused with a message | passed |
| Foreign.json is refused with a message | passed |
| Damaged or hostile files are cleaned | passed |

### Browser: Theme, keyboard and layout

| Check | Result |
|---|---|
| The light theme is kept after a refresh | passed |
| The dark theme is kept after a refresh | passed |
| The theme can follow the system | passed |
| Text contrast meets WCAG AA in both themes | passed |
| No page scrolls sideways between 320 and 1920 pixels | passed |
| Phones get a bottom navigation | passed |
| The bottom navigation works | passed |
| The knowledge map names the point under the mouse | passed |
| A cell of the map opens its topic | passed |
| All form fields and buttons have names for screen readers | passed |
| A streak appears after real activity on several days | passed |
| A few ticked boxes a day do not create a streak | passed |

### Browser: Robustness

| Check | Result |
|---|---|
| A second tab does not overwrite the first one | passed |
| Blocked storage leads to a clear warning, and the app still works | passed |

### Browser: Technical quality

| Check | Result |
|---|---|
| No script errors, console errors or network requests during the whole test | passed |

### Browser: Second browser

| Check | Result |
|---|---|
| The same 113 checks also pass in Google Chrome | passed |

### Archive

| Check | Result |
|---|---|
| The archive contains all 698 files with identical content (the script stops otherwise) | passed |
