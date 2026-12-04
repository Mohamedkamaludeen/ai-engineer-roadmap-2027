# Practical tasks — Module 12: Fine-Tuning and Model Adaptation

Solutions and explanations: `assessments/answer-keys/coding/12-fine-tuning.md`

**How to work on a coding challenge:** open its folder, complete `exercise.py`, then run `python -m pytest` in that folder. Running `python exercise.py` prints the demo. Compare it with `expected_output.txt`. Some tasks need extra packages, which are named in the task.

## 1. LoRA from scratch

*Coding challenge · Intermediate · Parameter-efficient methods*

Needs: torch

Folder: `assessments/coding/exercises/12-fine-tuning/p01_lora_from_scratch/`

**Problem**

Write `LoRALinear(base, r, alpha)`, a module that wraps an `nn.Linear`. It freezes the base and adds `(alpha / r) × B(A(x))`, where A and B are parameters `A` with shape (r, in_features) and `B` with shape (out_features, r). B starts at zero, A with small random values. Write `merge()` returning a new plain `nn.Linear` with the same behaviour. Write `apply_lora(model, names, r, alpha)`, which replaces all `nn.Linear` layers whose attribute name is in `names`, freezes every other parameter and returns `(trainable, total)` parameter counts.

**Input**

A PyTorch model, a set of attribute names, rank and alpha.

**Constraints**

- Directly after wrapping, outputs must be identical to the original
- Base weights must not change in training

**Starter code**

```python
import torch
from torch import nn


class LoRALinear(nn.Module):
    def __init__(self, base, r, alpha):
        super().__init__()
        raise NotImplementedError

    def forward(self, x):
        raise NotImplementedError

    def merge(self):
        raise NotImplementedError


def apply_lora(model, names, r=8, alpha=16):
    raise NotImplementedError
```

**Demo program**

```python
class Block(nn.Module):
    def __init__(self, d=256):
        super().__init__()
        self.q_proj, self.v_proj, self.ff = nn.Linear(d, d), nn.Linear(d, d), nn.Linear(d, 4 * d)
    def forward(self, x):
        return self.ff(self.q_proj(x) + self.v_proj(x))

for rank in (4, 16):
    trainable, total = apply_lora(Block(), {"q_proj", "v_proj"}, r=rank)
    print(f"rank {rank:2}: {trainable:,} of {total:,} parameters trainable ({trainable / total:.2%})")
```

**Expected output of the demo**

```text
rank  4: 4,096 of 398,848 parameters trainable (1.03%)
rank 16: 16,384 of 411,136 parameters trainable (3.99%)
```

**Edge cases**

- Layer without bias
- Merge with a non-zero B
- Layers that are not targeted stay frozen

**Validation criteria**

- [ ] All tests pass
- [ ] You can explain why A must not also start at zero

## 2. Build training examples with correct masking

*Coding challenge · Intermediate · Datasets*

Folder: `assessments/coding/exercises/12-fine-tuning/p02_build_training/`

**Problem**

Write `build_example(messages, encode, max_len)` for supervised fine-tuning. `messages` is a list of `{"role", "content"}`. `encode(text)` returns a list of token ids. Use the template: for each message `<|role|>` + newline + content + `<|end|>`. Return `{"input_ids", "labels"}`, where labels are −100 for everything except the assistant content and its `<|end|>`. If the example is longer than `max_len`, return `None`. Raise `ValueError` if no assistant message exists or the last message is not from the assistant.

**Input**

Messages, an encoding function and an integer.

**Constraints**

- Encode header, content and end marker separately so the boundaries are exact
- All assistant turns contribute to the loss

**Starter code**

```python
IGNORE = -100


def build_example(messages, encode, max_len):
    raise NotImplementedError
```

**Demo program**

```python
vocabulary = {}
def encode(text):
    import re
    return [vocabulary.setdefault(t, len(vocabulary)) for t in re.findall(r"<\|\w+\|>|\w+|\S|\n", text)]

chat = [{"role": "user", "content": "Classify: late delivery"}, {"role": "assistant", "content": "shipping"}]
example = build_example(chat, encode, 64)
names = {v: k for k, v in vocabulary.items()}
for token, label in zip(example["input_ids"], example["labels"]):
    print(f"{names[token]!r:16} {'learn' if label != IGNORE else '-'}")
```

**Expected output of the demo**

```text
'<|user|>'       -
'\n'             -
'Classify'       -
':'              -
'late'           -
'delivery'       -
'<|end|>'        -
'<|assistant|>'  -
'\n'             -
'shipping'       learn
'<|end|>'        learn
```

**Edge cases**

- Several assistant turns
- Example longer than the limit
- Last message from the user

**Validation criteria**

- [ ] All tests pass
- [ ] You can predict the behaviour if the end marker were masked

## 3. Dataset audit and leakage-free split

*Coding challenge · Intermediate · Datasets*

Folder: `assessments/coding/exercises/12-fine-tuning/p03_dataset_audit/`

**Problem**

Write `audit(train, test, near=0.8)` for lists of `{"prompt", "answer"}`. Return a dictionary with `duplicates` (count of exact duplicate prompts within train after normalising case and whitespace), `conflicts` (sorted list of normalised prompts that appear in train with different normalised answers), `exact_leaks` (indexes of test items whose prompt occurs in train), `near_leaks` (indexes of other test items whose Jaccard similarity of word 3-gram sets with any train prompt is at least `near`), and `empty` (count of train items with an empty answer).

**Input**

Two lists of dictionaries and a threshold.

**Constraints**

- For prompts shorter than three words use the whole tuple of words as a single 3-gram
- `duplicates` counts items beyond the first occurrence

**Starter code**

```python
def audit(train, test, near=0.8):
    raise NotImplementedError
```

**Demo program**

```python
train = [{"prompt": "Translate the product name for the German shop page", "answer": "A"},
         {"prompt": "translate the product name for the german shop page", "answer": "B"},
         {"prompt": "Summarise this ticket", "answer": ""}]
test = [{"prompt": "Translate the product name for the German shop page now", "answer": "A"},
        {"prompt": "Write a refund email", "answer": "C"}]
for name, value in audit(train, test).items():
    print(f"{name:12} {value}")
```

**Expected output of the demo**

```text
duplicates   1
conflicts    ['translate the product name for the german shop page']
exact_leaks  []
near_leaks   [0]
empty        1
```

**Edge cases**

- Prompts with fewer than three words
- Same prompt with conflicting answers
- Differences only in case or spacing

**Validation criteria**

- [ ] All tests pass
- [ ] You can decide what to do with each finding: remove, correct or move to another split

## 4. Memory and parameter arithmetic

*Output prediction · Intermediate · Parameter-efficient methods*

Folder: `assessments/coding/exercises/12-fine-tuning/p04_memory_and_parameter/`

**Problem**

Estimate each value on paper first, then run the calculation.

**Program**

```python
def full_training_gb(billions):
    # float32 weights + gradients + two AdamW states
    return billions * 4 * 4


def lora_params(layers, d_in, d_out, r, modules):
    return layers * modules * r * (d_in + d_out)


def qlora_gb(billions, trainable):
    base = billions * 0.5
    adapters = trainable * 4 * 4 / 1e9
    return base, adapters


print("full fine-tuning 8B:", full_training_gb(8), "GB before activations")
trainable = lora_params(layers=32, d_in=4096, d_out=4096, r=16, modules=2)
print("LoRA parameters:", f"{trainable:,}", f"({trainable / 8e9:.3%} of the model)")
base, adapters = qlora_gb(8, trainable)
print("QLoRA base:", base, "GB, adapters with optimiser:", round(adapters, 2), "GB")
print("adapter file at 16-bit:", round(trainable * 2 / 1e6, 1), "MB")
```

**Validation criteria**

- [ ] Estimates within a factor of 1.5
- [ ] You can name what is missing from the QLoRA estimate

## 5. The adapter that learned the wrong thing

*Debugging exercise · Advanced · Training*

Needs: torch

Folder: `assessments/coding/exercises/12-fine-tuning/p05_the_adapter/`

**Problem**

This training step should teach a frozen model to answer through a trainable adapter. After training, the base model is damaged and the loss includes padding and the prompt. Find three defects.

**Program**

```python
import torch
from torch import nn

IGNORE = -100


def training_step(base, adapter, head, ids, labels, pad_id, optimizer_class=torch.optim.SGD):
    optimizer = optimizer_class([*base.parameters(), *adapter.parameters()], lr=0.1)
    hidden = base(ids)
    logits = head(hidden + adapter(hidden))
    targets = torch.where(labels == IGNORE, ids, labels)
    loss = nn.functional.cross_entropy(logits.flatten(0, 1), targets.flatten())
    loss.backward()
    optimizer.step()
    return loss.item()
```

**Validation criteria**

- [ ] All tests pass
- [ ] You can explain how each defect would appear in the generated text

## 6. Controlled fine-tuning experiment

*Implementation task · Advanced · Evaluation*

**Problem**

Choose a narrow task, for example turning support tickets into a fixed JSON summary. Create at least 300 training, 50 validation and 100 test examples. Compare four systems: small base model with a short prompt, the same with your best few-shot prompt, the small model with a LoRA adapter, and a larger model with your best prompt.

**Expected result**

A report with dataset card, configuration, learning curves, a results table with intervals, regressions, cost and latency, and a clear recommendation. Exact scores depend on task and model.

**Validation criteria**

- [ ] Criteria defined before training
- [ ] Four systems on the same test set
- [ ] Regression and safety checks included
- [ ] Recommendation with conditions

## 7. "Train it on our documents"

*Scenario · Intermediate · Deciding to fine-tune*

**Problem**

A company wants to fine-tune a model on 20,000 internal PDFs so that employees can ask questions. Policies change monthly, some documents are confidential to departments, and managers want to see sources. The vendor proposes fine-tuning for 80,000. Advise the company.

**Expected result**

A clear recommendation with the reasons connected to the three facts, an alternative, and a cheap experiment.

**Validation criteria**

- [ ] Each of the three facts used as an argument
- [ ] An alternative with a small experiment
- [ ] A fair statement of when fine-tuning would help

## 8. Adapters for 40 customers

*Design decision · Advanced · Deployment and responsibility*

**Problem**

A software company wants an individual writing style for 40 customers in its text assistant. All use the same 8B base model. Each customer has 200 to 800 approved texts. Traffic is uneven: three customers cause 60% of requests. Design training, serving, isolation and lifecycle.

**Expected result**

A decision between prompts and adapters, a serving concept, data isolation, evaluation and an update process.

**Validation criteria**

- [ ] Prompt baseline considered first
- [ ] Adapter selected from the authenticated tenant
- [ ] Cache strategy for uneven traffic
- [ ] Contract end and base model change planned
