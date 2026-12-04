# Solutions — Module 17: Advanced AI Engineering

## 1. Word and character error rate with alignment

*Coding challenge*

**Reference solution**

```python
import re


def align(reference, hypothesis):
    rows, cols = len(reference) + 1, len(hypothesis) + 1
    cost = [[0] * cols for _ in range(rows)]
    for i in range(rows):
        cost[i][0] = i
    for j in range(cols):
        cost[0][j] = j
    for i in range(1, rows):
        for j in range(1, cols):
            different = reference[i - 1] != hypothesis[j - 1]
            cost[i][j] = min(cost[i - 1][j - 1] + different, cost[i - 1][j] + 1, cost[i][j - 1] + 1)
    i, j, subs, dels, ins = rows - 1, cols - 1, 0, 0, 0
    while i or j:
        different = bool(i and j) and reference[i - 1] != hypothesis[j - 1]
        if i and j and cost[i][j] == cost[i - 1][j - 1] + different:
            subs += different
            i, j = i - 1, j - 1
        elif i and cost[i][j] == cost[i - 1][j] + 1:
            dels += 1
            i -= 1
        else:
            ins += 1
            j -= 1
    return subs, dels, ins


def _rate(reference, hypothesis):
    if not reference:
        return float(bool(hypothesis))
    return round(sum(align(reference, hypothesis)) / len(reference), 4)


def wer(reference, hypothesis):
    words = lambda text: re.sub(r"[^\w\s]", "", text.lower()).split()
    return _rate(words(reference), words(hypothesis))


def cer(reference, hypothesis):
    return _rate(reference, hypothesis)
```

**Explanation**

The second sentence has the higher error rate and no harm; the first has one substitution and transfers the wrong amount. Report errors on critical entities in addition to the overall rate.

## 2. Invoice validation and routing

*Coding challenge*

**Reference solution**

```python
from datetime import date
from decimal import ROUND_HALF_UP, Decimal

TOLERANCE = Decimal("0.02")


def validate(invoice, known_suppliers, seen, today):
    issues = []
    money = lambda key: Decimal(invoice[key])
    clean = lambda iban: iban.replace(" ", "").upper()
    supplier = invoice["supplier"]
    if supplier not in known_suppliers:
        issues.append("unknown supplier")
    elif clean(known_suppliers[supplier]) != clean(invoice["iban"]):
        issues.append("iban changed")
    if (supplier, invoice["number"]) in seen:
        issues.append("duplicate")
    if date.fromisoformat(invoice["date"]) > date.fromisoformat(today):
        issues.append("date in future")
    net = sum((Decimal(l["qty"]) * Decimal(l["price"]) for l in invoice["lines"]), Decimal(0))
    tax = (money("net") * Decimal(invoice["tax_rate"])).quantize(Decimal("0.01"), ROUND_HALF_UP)
    if abs(net - money("net")) > TOLERANCE:
        issues.append("net mismatch")
    if abs(tax - money("tax")) > TOLERANCE:
        issues.append("tax mismatch")
    if abs(money("net") + money("tax") - money("total")) > TOLERANCE:
        issues.append("total mismatch")
    return issues


def route(invoice, issues):
    if {"iban changed", "duplicate"} & set(issues):
        return "block"
    if issues or Decimal(invoice["total"]) > 10_000:
        return "review"
    return "auto"
```

**Explanation**

Arithmetic and master-data checks find errors of OCR, of the model and of the sender, without asking a model for its confidence. A changed bank account is the typical sign of invoice fraud, so it is blocked even if everything else is perfect.

## 3. Multi-hop questions on a knowledge graph

*Coding challenge*

**Reference solution**

```python
class Graph:
    def __init__(self):
        self.names, self.edges = {}, {}

    def alias(self, name, canonical):
        self.names[name.lower()] = canonical

    def _resolve(self, name):
        return self.names.setdefault(name.lower(), name)

    def add(self, subject, relation, object, source):
        s, o = self._resolve(subject), self._resolve(object)
        for a, r, b in ((s, relation, o), (o, "~" + relation, s)):
            self.edges.setdefault((a, r), {}).setdefault(b, set()).add(source)

    def paths(self, start, relations):
        if start.lower() not in self.names:
            return []
        frontier = [([self._resolve(start)], [])]
        for relation in relations:
            frontier = [
                (path + [target], used + ["+".join(sorted(sources))])
                for path, used in frontier
                for target, sources in self.edges.get((path[-1], relation), {}).items()
                if target not in path
            ]
        return [{"path": p, "sources": s} for p, s in sorted(frontier)]
```

**Explanation**

The question needs three relations, and no single document contains the answer, which is the situation where a graph beats text search. Sources on each edge keep the answer verifiable. Alias handling is the small version of entity resolution, usually the hardest part in practice.

## 4. Speculative decoding arithmetic

*Output prediction*

**Output**

```text
4 drafts at 70%: 1.77 accepted on average
acceptance 30%: [1.16, 1.02, 0.79]
acceptance 60%: [1.63, 1.65, 1.37]
acceptance 90%: [2.26, 2.93, 3.4]
expensive draft model: 0.89
```

**Explanation**

A draft is useful only if all earlier drafts were accepted, so the expected number of accepted tokens is a geometric sum. With low acceptance, longer drafts waste work. The draft model must be much cheaper than the large model: at 40% of its cost, there is no gain. Real values depend on hardware and batching, so measure them.

## 5. The image pipeline that loses the details

*Debugging exercise*

**Reference solution**

```python
import numpy as np


def downscale(image, max_side):
    step = max(1, int(np.ceil(max(image.shape) / max_side)))
    return image[::step, ::step]


def prepare(image, box, max_side=100, margin=0.1):
    """Crop first in original pixels (rows are y), then scale only if necessary."""
    x, y, w, h = box
    mx, my = int(w * margin), int(h * margin)
    top, left = max(0, y - my), max(0, x - mx)
    crop = image[top:min(image.shape[0], y + h + my), left:min(image.shape[1], x + w + mx)]
    if crop.size == 0:
        raise ValueError("box lies outside the image")
    return downscale(crop, max_side)


if __name__ == "__main__":
    photo = np.zeros((3000, 4000), dtype=int)
    photo[500:540, 2000:2080] = np.arange(40 * 80).reshape(40, 80) + 1
    crop = prepare(photo, (2000, 500, 80, 40))
    print("crop shape:", crop.shape, "| label pixels kept:", int((crop > 0).sum()), "of", 40 * 80)
```

**Output of the corrected program**

```text
crop shape: (48, 96) | label pixels kept: 3200 of 3200
```

**Explanation**

1. The image is scaled down before cropping, so the label loses almost all pixels. 2. The box is given in original pixels but applied to the small image. 3. Arrays are indexed by row (y) first, and the code uses x first. Cropping first with a small margin keeps the detail. The same "find, then crop, then read" pattern helps with vision-language models.

## 6. Field extraction benchmark

*Implementation task*

**Model answer**

Include easy digital files, scans, photos and at least three complex tables. Define normalisation rules for dates and money before comparing. Run each method twice to see variation. Typical results: text extraction wins on clean digital files with lower cost and exact characters; the vision model wins on complicated layouts and photos, and sometimes invents values that look plausible. A good rule: use embedded text if available and the checks pass, otherwise the vision model, and send the document to a person if the two disagree on a critical field. Agreement between two independent methods is a better confidence signal than a model's own statement.

**Explanation**

The result is a routing decision with numbers instead of a belief about the "best" model.

## 7. Voice agent for appointment booking

*Scenario*

**Model answer**

Safety first: detect signs of emergency from the first sentence with a low threshold, connect immediately to a person or the emergency instruction, and test this path daily. Critical values: confirm date, time and name in a structured way ("Tuesday the 14th of April at 9:30, is that right?"), offer two concrete slots instead of open questions, verify names through the phone number or date of birth and spelling, and write to the calendar only after confirmation. Vocabulary hints for names of doctors and places improve recognition. Conversation: a greeting under three seconds, interruption allowed, short sentences. Latency: streaming recognition, a small fast model for dialogue steps, speech from the first sentence, and a short spoken signal while the calendar is queried; target below 1.2 s. Metrics: correct appointments instead of word accuracy, success without a person, interruptions, gap p95, and recall for emergencies. Review a sample of calls with consent and publish a simple way to reach a person.

**Explanation**

The average word accuracy hid the fact that errors were concentrated where they matter most.

## 8. Offline assistant for field technicians

*Design decision*

**Model answer**

On the device: an index of the relevant manuals (text chunks, table data, diagram descriptions and page images), a small embedding model, keyword search for part numbers, and a 2–4B language model quantised to 4 bits that uses about 2–3 GB. Answers are short and always show the original page and diagram, because the technician must be able to verify. If the evidence is weak, the app shows the best pages without a generated answer. The index is built in the cloud, where strong vision models create diagram descriptions once, under review. Updates: signed packages per manual with version and checksum, downloaded over Wi-Fi at the base; the app shows the date of the manuals and blocks use of withdrawn safety sections. Evaluation: 150 real questions, of which a third concern diagrams, run on the real tablet, measuring retrieval recall, correct answers, time and battery for a shift. Fallback: a cloud model when a network exists, with the same interface. Feedback is stored locally and synchronised later.

**Explanation**

Expensive processing happens once in the cloud, and the device only retrieves and formulates. Showing the original page compensates for the limits of the small model.
