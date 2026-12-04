# Practical tasks — Module 06: NLP and Transformer Architecture

Solutions and explanations: `assessments/answer-keys/coding/06-nlp-transformers.md`

**How to work on a coding challenge:** open its folder, complete `exercise.py`, then run `python -m pytest` in that folder. Running `python exercise.py` prints the demo. Compare it with `expected_output.txt`. Some tasks need extra packages, which are named in the task.

## 1. Byte-pair encoding from scratch

*Coding challenge · Intermediate · Tokenisation*

Folder: `assessments/coding/exercises/06-nlp-transformers/p01_byte_pair_encoding/`

**Problem**

Write `train_bpe(words, merges)` where `words` maps a word to its frequency. Start from single characters and perform up to `merges` merges of the most frequent adjacent pair. On ties choose the lexicographically smallest pair. Return the ordered list of merged pairs. Write `encode(word, merge_list)` that applies the merges in order and returns the list of pieces.

**Input**

A dictionary of words and counts, and an integer.

**Constraints**

- Standard library only
- Stop early when no pair remains
- Merges apply left to right and never overlap

**Starter code**

```python
def train_bpe(words, merges):
    raise NotImplementedError


def encode(word, merge_list):
    raise NotImplementedError
```

**Demo program**

```python
corpus = {"token": 8, "tokens": 5, "tokeniser": 4, "broken": 3, "spoken": 2}
merges = train_bpe(corpus, 6)
print(merges)
for word in ["tokens", "tokenise", "awoken", "cat"]:
    print(word, encode(word, merges))
```

**Expected output of the demo**

```text
[('e', 'n'), ('k', 'en'), ('o', 'ken'), ('t', 'oken'), ('token', 's'), ('e', 'r')]
tokens ['tokens']
tokenise ['token', 'i', 's', 'e']
awoken ['a', 'w', 'oken']
cat ['c', 'a', 't']
```

**Edge cases**

- Word with one character
- Repeated characters such as "aaa"
- More merges requested than possible

**Validation criteria**

- [ ] All tests pass
- [ ] You can explain why merge order matters

## 2. Causal multi-head attention

*Coding challenge · Intermediate · Attention*

Needs: torch

Folder: `assessments/coding/exercises/06-nlp-transformers/p02_causal_multi_head/`

**Problem**

Implement `attention(q, k, v, mask=None)` (scaled dot-product, returning output and weights) and a module `CausalSelfAttention(d_model, n_heads)` whose forward takes (batch, time, d_model) and returns the same shape. Use one linear layer `qkv` and one linear layer `out`, both without bias.

**Input**

Float tensors. `mask` is a boolean tensor where True means "may attend".

**Constraints**

- Do not use `nn.MultiheadAttention` or `scaled_dot_product_attention`
- Raise `ValueError` if d_model is not divisible by n_heads
- Changing a token must not change the output of earlier positions

**Starter code**

```python
import torch
from torch import nn


def attention(q, k, v, mask=None):
    raise NotImplementedError


class CausalSelfAttention(nn.Module):
    def __init__(self, d_model, n_heads):
        super().__init__()
        raise NotImplementedError

    def forward(self, x):
        raise NotImplementedError
```

**Demo program**

```python
torch.manual_seed(0)
x = torch.randn(1, 4, 8)
_, weights = attention(x, x, x, torch.ones(4, 4, dtype=torch.bool).tril())
print("future weights all zero:", bool((weights.triu(1) == 0).all()))
print("rows sum to one:", bool(torch.allclose(weights.sum(-1), torch.ones(1, 4))))
layer = CausalSelfAttention(d_model=64, n_heads=8)
print("output shape:", tuple(layer(torch.randn(2, 10, 64)).shape))
print("parameters:", sum(p.numel() for p in layer.parameters()))
```

**Expected output of the demo**

```text
future weights all zero: True
rows sum to one: True
output shape: (2, 10, 64)
parameters: 16384
```

**Edge cases**

- Sequence of length 1
- d_model not divisible by heads
- Changing the last token

**Validation criteria**

- [ ] All tests pass
- [ ] You can say every shape aloud
- [ ] You can explain what breaks if the final transpose is omitted

## 3. TF-IDF search engine

*Coding challenge · Beginner · Text processing*

Folder: `assessments/coding/exercises/06-nlp-transformers/p03_tf_idf_search_engine/`

**Problem**

Write a class `TfIdfIndex(documents)` with a method `search(query, k)` returning a list of `(document_index, score)` sorted by score from high to low, then by index. Tokenise by lower-casing and matching `[a-z0-9]+`. Term weight is `count × ln((1 + N) / (1 + df)) + count` (smoothed IDF plus one). Scores are cosine similarities rounded to 4 decimals. Return only documents with a score above 0.

**Input**

A list of strings, a query string and an integer k.

**Constraints**

- Standard library only
- Query terms that are not in the vocabulary are ignored

**Starter code**

```python
import math
import re
from collections import Counter


class TfIdfIndex:
    def __init__(self, documents):
        raise NotImplementedError

    def search(self, query, k=3):
        raise NotImplementedError
```

**Demo program**

```python
docs = ["GPU memory is full during training", "Training loss becomes NaN", "How to free GPU memory", "Deploy the API to production"]
index = TfIdfIndex(docs)
for query in ["gpu memory", "nan loss in training", "vacation policy"]:
    print(query, "->", index.search(query, k=2))
```

**Expected output of the demo**

```text
gpu memory -> [(2, 0.5672), (0, 0.5055)]
nan loss in training -> [(1, 0.8508), (0, 0.1741)]
vacation policy -> []
```

**Edge cases**

- Query with no known terms
- Empty query
- A document repeated exactly

**Validation criteria**

- [ ] All tests pass
- [ ] You can name one query that this index cannot answer and explain why

## 4. Shapes through a tiny transformer

*Output prediction · Intermediate · The transformer*

Needs: torch

Folder: `assessments/coding/exercises/06-nlp-transformers/p04_shapes_through/`

**Problem**

Write down every printed shape and number before running.

**Program**

```python
import torch
from torch import nn

vocab, d, heads, time = 100, 32, 4, 6
ids = torch.randint(0, vocab, (2, time))
x = nn.Embedding(vocab, d)(ids)
print(tuple(x.shape))

q = x.view(2, time, heads, d // heads).transpose(1, 2)
print(tuple(q.shape))

scores = q @ q.transpose(-2, -1)
print(tuple(scores.shape))

merged = (scores.softmax(-1) @ q).transpose(1, 2).reshape(2, time, d)
logits = nn.Linear(d, vocab, bias=False)(merged)
print(tuple(logits.shape))

shift_logits, shift_labels = logits[:, :-1], ids[:, 1:]
print(tuple(shift_logits.shape), tuple(shift_labels.shape))
print(sum(p.numel() for p in nn.Linear(d, vocab, bias=False).parameters()))
```

**Validation criteria**

- [ ] All shapes predicted
- [ ] You can explain the shift in one sentence

## 5. The attention layer that cheats

*Debugging exercise · Advanced · Attention*

Needs: torch

Folder: `assessments/coding/exercises/06-nlp-transformers/p05_the_attention_layer/`

**Problem**

A language model with this layer reaches almost zero training loss within minutes and generates garbage. Find the two defects.

**Program**

```python
import math

import torch


def causal_attention(x):
    time, d = x.shape[-2:]
    scores = x @ x.transpose(-2, -1) / math.sqrt(d)
    weights = scores.softmax(dim=-2)
    mask = torch.ones(time, time).triu()
    return (weights * mask) @ x


if __name__ == "__main__":
    x = torch.randn(1, 5, 8)
    y = x.clone()
    y[:, -1] += 3
    print(torch.allclose(causal_attention(x)[:, 0], causal_attention(y)[:, 0]))
```

**Validation criteria**

- [ ] Both tests pass
- [ ] You can explain why loss near zero was the warning sign

## 6. Baseline versus transformer report

*Implementation task · Intermediate · Hugging Face in practice*

**Problem**

Choose a public-style text classification dataset with at least 3 classes and 2,000 examples. Train TF-IDF with logistic regression and fine-tune a small pretrained encoder. Report macro F1, per-class F1, training time, model size and CPU latency at p50 and p95.

**Expected result**

A table with both models on the same test split, an error analysis of 20 examples, and a deployment recommendation.

**Validation criteria**

- [ ] Same split and deduplicated data
- [ ] Latency measured on single requests
- [ ] Recommendation follows from the numbers

## 7. The multilingual cost surprise

*Scenario · Intermediate · Tokenisation*

**Problem**

A support assistant is priced per conversation. After launch in India and the Gulf region, gross margin falls from 60% to 15%, although conversations have the same number of words. Some users also report that the assistant "forgets" earlier messages. Explain both symptoms and propose measures.

**Expected result**

A token-based explanation for cost and context loss, a measurement, and at least three options with trade-offs.

**Validation criteria**

- [ ] Both symptoms explained by token counts
- [ ] Measurement proposed
- [ ] Three options with trade-offs
- [ ] Quality per language considered

## 8. Pick the model family

*Design decision · Intermediate · The transformer*

**Problem**

A publisher wants four features: tag articles with 200 topics, find related articles, write a three-sentence teaser, and answer reader questions about one article. Choose a model family for each, and decide what can be shared.

**Expected result**

A table with family, input and output, reason and cost level for each feature.

**Validation criteria**

- [ ] Encoder for tagging and similarity
- [ ] Decoder for writing and questions
- [ ] Notes when retrieval is unnecessary
- [ ] Offline vs online execution considered
