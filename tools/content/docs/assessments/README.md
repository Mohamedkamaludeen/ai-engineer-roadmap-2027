# Assessments

| Folder | Content |
|---|---|
| `mcq/` | {{mcq}} multiple-choice questions in 20 files, with difficulty and submodule |
| `interview/` | {{interview}} interview questions with follow-up questions and scenarios |
| `coding/` | {{practice}} practical tasks: coding challenges, debugging, output prediction, scenarios, design decisions and implementation tasks |
| `coding/exercises/` | Runnable folders for coding, debugging and prediction tasks |
| `answer-keys/` | Answers: `mcq/`, `interview/`, `coding/`, `validation/` (tasks of the curriculum), `projects/` (reference code) |

## Module exams

Use the dashboard: it selects 15 questions at random from all parts of the module, mixes the answers, calculates the score, explains every option and stores the result. With paper or a text editor, answer a file in `mcq/` and check it with the file of the same name in `answer-keys/mcq/`. Count a question only if you chose all correct options and no wrong one. Suggested passing score: 80%.

## Exercise folders

```text
assessments/coding/exercises/<module>/<exercise>/
├── exercise.py            starter code, or the program to repair or predict
├── test_exercise.py       tests (coding and most debugging tasks)
└── expected_output.txt    output of the demo (coding tasks)
```

1. Read the task in `coding/<module>.md` or in the dashboard.
2. Complete or repair `exercise.py`.
3. Run `python -m pytest` in the folder.
4. For coding tasks, run `python exercise.py` and compare the output with `expected_output.txt`, or paste it into the comparison field of the dashboard.
5. Read the explanation in `answer-keys/coding/`, even if your solution works.

The programs of prediction tasks contain no expected output. Write down your prediction first.
