# Solutions — Module 12: Fine-Tuning and Model Adaptation

## 1. LoRA from scratch

*Coding challenge*

**Reference solution**

```python
import torch
from torch import nn


class LoRALinear(nn.Module):
    def __init__(self, base, r, alpha):
        super().__init__()
        self.base, self.scale = base, alpha / r
        for p in base.parameters():
            p.requires_grad_(False)
        self.A = nn.Parameter(torch.randn(r, base.in_features) * 0.01)
        self.B = nn.Parameter(torch.zeros(base.out_features, r))

    def forward(self, x):
        return self.base(x) + self.scale * (x @ self.A.T @ self.B.T)

    def merge(self):
        merged = nn.Linear(self.base.in_features, self.base.out_features, bias=self.base.bias is not None)
        with torch.no_grad():
            merged.weight.copy_(self.base.weight + self.scale * self.B @ self.A)
            if self.base.bias is not None:
                merged.bias.copy_(self.base.bias)
        return merged


def apply_lora(model, names, r=8, alpha=16):
    for p in model.parameters():
        p.requires_grad_(False)
    for module in list(model.modules()):
        if isinstance(module, LoRALinear):
            continue
        for name, child in list(module.named_children()):
            if name in names and isinstance(child, nn.Linear):
                setattr(module, name, LoRALinear(child, r, alpha))
    trainable = sum(p.numel() for p in model.parameters() if p.requires_grad)
    return trainable, sum(p.numel() for p in model.parameters())
```

**Explanation**

B starts at zero, so the model is unchanged at step 0 and training moves away from a known state. Scaling by alpha/r keeps the size of the update comparable when you change the rank. Merging adds the product to the weights, so serving has no extra cost.

## 2. Build training examples with correct masking

*Coding challenge*

**Reference solution**

```python
IGNORE = -100


def build_example(messages, encode, max_len):
    if not messages or messages[-1]["role"] != "assistant":
        raise ValueError("the last message must come from the assistant")
    input_ids, labels = [], []
    for message in messages:
        header = encode(f"<|{message['role']}|>\n")
        body = encode(message["content"]) + encode("<|end|>")
        input_ids += header + body
        learn = message["role"] == "assistant"
        labels += [IGNORE] * len(header) + (body if learn else [IGNORE] * len(body))
    if len(input_ids) > max_len:
        return None
    return {"input_ids": input_ids, "labels": labels}
```

**Explanation**

Learning the end marker teaches the model to stop. Dropping too-long examples is safer than truncating, because a cut example teaches the model to stop in the middle or to omit the end. The demo print is the check that you should do with your real tokeniser before every training run.

## 3. Dataset audit and leakage-free split

*Coding challenge*

**Reference solution**

```python
def _norm(text):
    return " ".join(text.lower().split())


def _grams(text):
    words = _norm(text).split()
    if len(words) < 3:
        return {tuple(words)}
    return {tuple(words[i:i + 3]) for i in range(len(words) - 2)}


def audit(train, test, near=0.8):
    answers, duplicates = {}, 0
    for item in train:
        key = _norm(item["prompt"])
        duplicates += key in answers
        answers.setdefault(key, set()).add(_norm(item["answer"]))
    train_grams = [_grams(key) for key in answers]
    exact, close = [], []
    for index, item in enumerate(test):
        key = _norm(item["prompt"])
        if key in answers:
            exact.append(index)
            continue
        grams = _grams(key)
        if any(len(grams & other) / len(grams | other) >= near for other in train_grams):
            close.append(index)
    return {
        "duplicates": duplicates,
        "conflicts": sorted(k for k, a in answers.items() if len(a) > 1),
        "exact_leaks": exact,
        "near_leaks": close,
        "empty": sum(not item["answer"].strip() for item in train),
    }
```

**Explanation**

Conflicting answers teach the model an average that nobody wants, and leaks make the evaluation worthless. N-gram overlap is a simple way to find near-copies; embeddings find paraphrases too, at higher cost.

## 4. Memory and parameter arithmetic

*Output prediction*

**Output**

```text
full fine-tuning 8B: 128 GB before activations
LoRA parameters: 8,388,608 (0.105% of the model)
QLoRA base: 4.0 GB, adapters with optimiser: 0.13 GB
adapter file at 16-bit: 16.8 MB
```

**Explanation**

Full fine-tuning needs weights, gradients and two optimiser states in 32-bit, so about 16 bytes per parameter. LoRA trains about 0.1% of the model, so gradients and optimiser state almost vanish, and the 4-bit base fits on a consumer GPU. Activations come on top in both cases and grow with sequence length and batch size. The adapter is a small file, which makes versioning and several variants practical.

## 5. The adapter that learned the wrong thing

*Debugging exercise*

**Reference solution**

```python
import torch
from torch import nn

IGNORE = -100


def training_step(base, adapter, head, ids, labels, pad_id, optimizer_class=torch.optim.SGD):
    for module in (base, head):
        for p in module.parameters():
            p.requires_grad_(False)
    optimizer = optimizer_class(adapter.parameters(), lr=0.1)
    hidden = base(ids)
    logits = head(hidden + adapter(hidden))
    targets = labels.masked_fill(ids == pad_id, IGNORE)
    loss = nn.functional.cross_entropy(
        logits[:, :-1].flatten(0, 1), targets[:, 1:].flatten(), ignore_index=IGNORE
    )
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()
    return loss.item()
```

**Explanation**

1. The optimiser receives the base parameters, so the "frozen" model changes. 2. Masked labels are replaced with the input ids, so prompt and padding count in the loss. 3. Logits and targets are not shifted by one position, so the model learns to copy the current token instead of predicting the next. Gradients are also never cleared. Libraries handle the shift internally, and you must know whether yours does, or you will shift twice.

## 6. Controlled fine-tuning experiment

*Implementation task*

**Model answer**

Write the criteria first, for example "the adapter must reach at least 95% valid JSON and field accuracy not more than 2 points below the large model". Split by original ticket before augmentation. Run the smoke test, then one run with standard settings, and change only one factor in up to two further runs. Evaluate the exact artefact to be served, after merging or quantisation. Expect the few-shot prompt to be a strong competitor on accuracy and the adapter to win in format stability, prompt length and cost. If the large model has higher accuracy, show which field causes the gap. Include 20 general prompts and 20 safety prompts before and after. The recommendation must say what would change it, such as volume or a better base model.

**Explanation**

The value is the controlled comparison. A negative result with clear evidence is a success and a convincing portfolio piece.

## 7. "Train it on our documents"

*Scenario*

**Model answer**

Do not fine-tune for this purpose. Monthly changes would require constant retraining and old statements would remain in the weights. Department permissions cannot be enforced inside one model, because anything learned can appear for anyone. Sources cannot be given for knowledge from weights. Recommend RAG: ingestion with versions and access rights, hybrid search, answers with verified citations and abstention. Experiment in two weeks with 300 documents and 60 real questions: compare a simple RAG baseline with the model without documents. Fine-tuning can become useful later for a narrow reason, such as the company's answer style or a smaller model for cost, with a dataset of a few hundred examples and not with 20,000 raw PDFs. Ask the vendor how they would remove a withdrawn policy from the trained model; the answer usually ends the discussion.

**Explanation**

The three facts, change, permission and sources, each independently rule out fine-tuning as the main approach.

## 8. Adapters for 40 customers

*Design decision*

**Model answer**

First test whether a style guide with three to five examples in the prompt is enough; offer adapters only where a blind comparison shows a clear gain, because each adapter causes maintenance. For the rest, train one LoRA adapter per customer with an automated pipeline: check data, split, train with fixed configuration, evaluate on held-out texts and register with base revision, data hash and scores. Serve one base model with dynamically loaded adapters; keep the three busy ones always in memory and load the others with a cache. Load-test with mixed adapters, since mixed batches can reduce throughput. Isolation: data, adapters and logs are separated per customer, the adapter is selected from the authenticated tenant and never from request text, and there is a test that tenant A cannot select B's adapter. Lifecycle: retrain when the customer approves new texts or the base changes, delete adapter and data at the end of the contract, and prepare one project per year for migration to a new base model. The customers' contracts must allow the use of their texts for training.

**Explanation**

One shared base with small adapters fits the economics, but the first question remains whether a prompt is sufficient.
