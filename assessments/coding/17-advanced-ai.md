# Practical tasks — Module 17: Advanced AI Engineering

Solutions and explanations: `assessments/answer-keys/coding/17-advanced-ai.md`

**How to work on a coding challenge:** open its folder, complete `exercise.py`, then run `python -m pytest` in that folder. Running `python exercise.py` prints the demo. Compare it with `expected_output.txt`. Some tasks need extra packages, which are named in the task.

## 1. Word and character error rate with alignment

*Coding challenge · Intermediate · Speech and video*

Folder: `assessments/coding/exercises/17-advanced-ai/p01_word_and_character/`

**Problem**

Write `align(reference, hypothesis)` for two sequences. It returns a tuple `(substitutions, deletions, insertions)` of a minimum edit alignment. Write `wer(reference, hypothesis)` for texts (lower-case, remove punctuation, split by spaces) and `cer(reference, hypothesis)` for raw characters. Both return the error rate rounded to 4 decimals. If the reference is empty, return 0.0 for an empty hypothesis and 1.0 otherwise.

**Input**

Two strings (or two lists for `align`).

**Constraints**

- Dynamic programming, O(n × m)
- On equal cost prefer match or substitution, then deletion, then insertion

**Starter code**

```python
import re


def align(reference, hypothesis):
    raise NotImplementedError


def wer(reference, hypothesis):
    raise NotImplementedError


def cer(reference, hypothesis):
    raise NotImplementedError
```

**Demo program**

```python
pairs = [
    ("please transfer 250 to account 4417", "please transfer 215 to account 4417"),
    ("the meeting is on Tuesday", "um the meeting is on on Tuesday"),
]
for reference, hypothesis in pairs:
    s, d, i = align(reference.lower().split(), hypothesis.lower().split())
    print(f"WER {wer(reference, hypothesis):.2f}  substitutions={s} deletions={d} insertions={i}")
```

**Expected output of the demo**

```text
WER 0.17  substitutions=1 deletions=0 insertions=0
WER 0.40  substitutions=0 deletions=0 insertions=2
```

**Edge cases**

- Empty reference
- More insertions than reference words
- Differences only in punctuation

**Validation criteria**

- [ ] All tests pass
- [ ] You can explain why the rate may exceed 100%

## 2. Invoice validation and routing

*Coding challenge · Advanced · Document intelligence*

Folder: `assessments/coding/exercises/17-advanced-ai/p02_invoice_validation/`

**Problem**

Write `validate(invoice, known_suppliers, seen, today)`, returning a list of issue strings, and `route(invoice, issues)`. An invoice has `supplier`, `iban`, `number`, `date` (ISO string), `lines` (list of `qty`, `price`), `tax_rate`, `net`, `tax`, `total`. `known_suppliers` maps a name to an IBAN; `seen` is a set of `(supplier, number)`. Issues in order: `"unknown supplier"`, `"iban changed"`, `"duplicate"`, `"date in future"`, `"net mismatch"`, `"tax mismatch"`, `"total mismatch"`. Use `Decimal` with a tolerance of 0.02. `route` returns `"block"` for changed IBAN or duplicate, `"review"` for any other issue or a total above 10,000, otherwise `"auto"`.

**Input**

Money values are strings such as `"1200.50"`.

**Constraints**

- No floating-point arithmetic for money
- A supplier that is unknown cannot have a changed IBAN
- Compare IBANs without spaces and case

**Starter code**

```python
from decimal import Decimal


def validate(invoice, known_suppliers, seen, today):
    raise NotImplementedError


def route(invoice, issues):
    raise NotImplementedError
```

**Demo program**

```python
suppliers = {"Northwind Paper": "GB33BUKB20201555555555"}
invoice = {"supplier": "Northwind Paper", "iban": "GB94BARC10201530093459", "number": "A-310", "date": "2027-02-11",
           "lines": [{"qty": "40", "price": "4.25"}], "tax_rate": "0.20", "net": "170.00", "tax": "34.00", "total": "240.00"}
issues = validate(invoice, suppliers, set(), "2027-02-20")
print(issues, "->", route(invoice, issues))
```

**Expected output of the demo**

```text
['iban changed', 'total mismatch'] -> block
```

**Edge cases**

- Rounding difference of one cent
- IBAN in different notation
- Unknown supplier

**Validation criteria**

- [ ] All tests pass
- [ ] You can add one check from your own business knowledge

## 3. Multi-hop questions on a knowledge graph

*Coding challenge · Advanced · Advanced retrieval and knowledge*

Folder: `assessments/coding/exercises/17-advanced-ai/p03_multi_hop_questions/`

**Problem**

Write a class `Graph()` with `add(subject, relation, object, source)`, `alias(name, canonical)` and `paths(start, relations)`. `paths` follows a list of relations, where `"~owns"` means following `owns` backward. It returns a list of `{"path": [entities], "sources": [...]}` sorted by path. Names are resolved case-insensitively through aliases.

**Input**

Strings.

**Constraints**

- A path must not visit an entity twice
- If the same fact was added from several sources, keep all sources, sorted, joined with `"+"`
- Unknown start gives an empty list

**Starter code**

```python
class Graph:
    def __init__(self):
        raise NotImplementedError

    def alias(self, name, canonical):
        raise NotImplementedError

    def add(self, subject, relation, object, source):
        raise NotImplementedError

    def paths(self, start, relations):
        raise NotImplementedError
```

**Demo program**

```python
graph = Graph()
graph.alias("Orion Holding Ltd", "Orion")
graph.add("Delta Parts", "supplies", "Our Plant", "contract-12")
graph.add("Orion Holding Ltd", "owns", "Delta Parts", "register-3")
graph.add("Orion", "owns", "Competitor X", "news-8")
graph.add("Blue Steel", "supplies", "Our Plant", "contract-19")
print("Which suppliers share an owner with another company?")
for result in graph.paths("Our Plant", ["~supplies", "~owns", "owns"]):
    print(" -> ".join(result["path"]), "| evidence:", result["sources"])
```

**Expected output of the demo**

```text
Which suppliers share an owner with another company?
Our Plant -> Delta Parts -> Orion -> Competitor X | evidence: ['contract-12', 'register-3', 'news-8']
```

**Edge cases**

- Aliases
- Same fact from several documents
- Cycles

**Validation criteria**

- [ ] All tests pass
- [ ] You can name three questions from your work that need this, or conclude that you do not need it

## 4. Speculative decoding arithmetic

*Output prediction · Advanced · Efficient and local models*

Folder: `assessments/coding/exercises/17-advanced-ai/p04_speculative_decoding/`

**Problem**

Estimate for which acceptance rates drafting is worthwhile.

**Program**

```python
def accepted(p, k):
    return sum(p**i for i in range(1, k + 1))


def speedup(p, k, draft_cost):
    tokens_per_round = accepted(p, k) + 1
    cost_per_round = 1 + k * draft_cost
    return tokens_per_round / cost_per_round


print("4 drafts at 70%:", round(accepted(0.7, 4), 2), "accepted on average")
for p in (0.3, 0.6, 0.9):
    print(f"acceptance {p:.0%}:", [round(speedup(p, k, 0.1), 2) for k in (2, 4, 8)])
print("expensive draft model:", round(speedup(0.6, 4, 0.4), 2))
```

**Validation criteria**

- [ ] You can explain why more drafts are not always better
- [ ] You can name the two quantities to measure first

## 5. The image pipeline that loses the details

*Debugging exercise · Intermediate · Vision*

Needs: numpy

Folder: `assessments/coding/exercises/17-advanced-ai/p05_the_image_pipeline/`

**Problem**

The label on a photo is always misread. Images are represented as arrays of (height, width). The pipeline scales the whole image down to 100 pixels and swaps coordinates. Fix it so that the region keeps its full resolution.

**Program**

```python
import numpy as np


def downscale(image, max_side):
    step = max(1, int(np.ceil(max(image.shape) / max_side)))
    return image[::step, ::step]


def prepare(image, box, max_side=100):
    """box = (x, y, width, height) in pixels of the original image."""
    small = downscale(image, max_side)
    x, y, w, h = box
    return small[x:x + w, y:y + h]
```

**Validation criteria**

- [ ] All tests pass
- [ ] You can explain the axis order without looking it up

## 6. Field extraction benchmark

*Implementation task · Intermediate · Document intelligence*

**Problem**

Collect 20 documents of one type (create or anonymise them). Label 6 fields each. Compare OCR or text extraction plus a text model with a vision-language model directly. Report accuracy per field, cost per document and time.

**Expected result**

A table per field and method, at least five analysed errors, and a routing rule that combines both methods.

**Validation criteria**

- [ ] Per-field metrics
- [ ] Error analysis with examples
- [ ] Cost and time included
- [ ] Routing rule derived from results

## 7. Voice agent for appointment booking

*Scenario · Advanced · Speech and video*

**Problem**

A clinic chain tests a phone voice agent. Results: 91% word accuracy, but 14% of appointments have a wrong date or name; callers interrupt the long greeting; average response gap 2.8 s; 6% of calls contain an emergency. Improve the system.

**Expected result**

Measures for critical entities, conversation design, latency and safety, with metrics.

**Validation criteria**

- [ ] Emergency path first
- [ ] Confirmation of critical values
- [ ] Latency measures with a target
- [ ] Outcome metrics instead of only word accuracy

## 8. Offline assistant for field technicians

*Design decision · Advanced · Efficient and local models*

**Problem**

Technicians repair pumps in areas without a network. They need answers from 900 pages of manuals with diagrams, on rugged tablets with 8 GB of memory. Manuals change quarterly. Design the solution.

**Expected result**

A split between device and cloud, model and index choice, update process, evaluation and fallbacks.

**Validation criteria**

- [ ] Memory calculation included
- [ ] Original page always shown
- [ ] Signed, versioned updates
- [ ] Evaluation on the real device
