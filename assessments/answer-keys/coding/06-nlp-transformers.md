# Solutions — Module 06: NLP and Transformer Architecture

## 1. Byte-pair encoding from scratch

*Coding challenge*

**Reference solution**

```python
from collections import Counter


def _merge(pieces, pair):
    result, i = [], 0
    while i < len(pieces):
        if i + 1 < len(pieces) and (pieces[i], pieces[i + 1]) == pair:
            result.append(pieces[i] + pieces[i + 1])
            i += 2
        else:
            result.append(pieces[i])
            i += 1
    return result


def train_bpe(words, merges):
    state = {word: list(word) for word in words}
    learned = []
    for _ in range(merges):
        counts = Counter()
        for word, pieces in state.items():
            for pair in zip(pieces, pieces[1:]):
                counts[pair] += words[word]
        if not counts:
            break
        best = min(counts, key=lambda pair: (-counts[pair], pair))
        learned.append(best)
        state = {word: _merge(pieces, best) for word, pieces in state.items()}
    return learned


def encode(word, merge_list):
    pieces = list(word)
    for pair in merge_list:
        pieces = _merge(pieces, pair)
    return pieces
```

**Explanation**

Training counts pairs weighted by word frequency and records merges in order. Encoding replays the same order, because later merges depend on earlier ones. Unknown words are still representable as characters, which is why subword models have no out-of-vocabulary problem.

## 2. Causal multi-head attention

*Coding challenge*

**Reference solution**

```python
import math

import torch
from torch import nn


def attention(q, k, v, mask=None):
    scores = q @ k.transpose(-2, -1) / math.sqrt(q.size(-1))
    if mask is not None:
        scores = scores.masked_fill(~mask, float("-inf"))
    weights = scores.softmax(dim=-1)
    return weights @ v, weights


class CausalSelfAttention(nn.Module):
    def __init__(self, d_model, n_heads):
        super().__init__()
        if d_model % n_heads:
            raise ValueError("d_model must be divisible by n_heads")
        self.n_heads = n_heads
        self.qkv = nn.Linear(d_model, 3 * d_model, bias=False)
        self.out = nn.Linear(d_model, d_model, bias=False)

    def forward(self, x):
        batch, time, d_model = x.shape
        split = lambda t: t.view(batch, time, self.n_heads, d_model // self.n_heads).transpose(1, 2)
        q, k, v = (split(t) for t in self.qkv(x).chunk(3, dim=-1))
        mask = torch.ones(time, time, dtype=torch.bool, device=x.device).tril()
        mixed, _ = attention(q, k, v, mask)
        return self.out(mixed.transpose(1, 2).reshape(batch, time, d_model))
```

**Explanation**

Splitting into heads reshapes (batch, time, d) into (batch, heads, time, d/heads), so attention runs independently per head. Minus infinity before softmax gives exactly zero weight. After attention, transpose before reshape: reshaping without the transpose would mix tokens with heads and still give the right shape.

## 3. TF-IDF search engine

*Coding challenge*

**Reference solution**

```python
import math
import re
from collections import Counter


class TfIdfIndex:
    def __init__(self, documents):
        counts = [Counter(self._tokens(d)) for d in documents]
        df = Counter(term for c in counts for term in c)
        n = len(documents)
        self.idf = {term: math.log((1 + n) / (1 + f)) + 1 for term, f in df.items()}
        self.vectors = [self._unit(c) for c in counts]

    @staticmethod
    def _tokens(text):
        return re.findall(r"[a-z0-9]+", text.lower())

    def _unit(self, counts):
        weights = {t: c * self.idf[t] for t, c in counts.items() if t in self.idf}
        norm = math.sqrt(sum(w * w for w in weights.values()))
        return {t: w / norm for t, w in weights.items()} if norm else {}

    def search(self, query, k=3):
        q = self._unit(Counter(self._tokens(query)))
        scored = []
        for index, vector in enumerate(self.vectors):
            score = round(sum(w * vector.get(t, 0.0) for t, w in q.items()), 4)
            if score > 0:
                scored.append((index, score))
        return sorted(scored, key=lambda pair: (-pair[1], pair[0]))[:k]
```

**Explanation**

Unit vectors turn the cosine into a sparse dot product over shared terms. Rare terms get larger IDF weights. This is lexical retrieval; you will reuse the idea as the keyword half of hybrid search in Module 09.

## 4. Shapes through a tiny transformer

*Output prediction*

**Output**

```text
(2, 6, 32)
(2, 4, 6, 8)
(2, 4, 6, 6)
(2, 6, 100)
(2, 5, 100) (2, 5)
3200
```

**Explanation**

Ids (2, 6) become vectors (2, 6, 32). Four heads of size 8 give (2, 4, 6, 8), and scores compare every token with every token per head: (2, 4, 6, 6). The output head creates one logit per vocabulary entry for each position. Training shifts by one: positions 0–4 predict tokens 1–5, so both tensors have time length 5.

## 5. The attention layer that cheats

*Debugging exercise*

**Reference solution**

```python
import math

import torch


def causal_attention(x):
    time, d = x.shape[-2:]
    scores = x @ x.transpose(-2, -1) / math.sqrt(d)
    allowed = torch.ones(time, time, dtype=torch.bool).tril()
    weights = scores.masked_fill(~allowed, float("-inf")).softmax(dim=-1)
    return weights @ x


if __name__ == "__main__":
    torch.manual_seed(0)
    x = torch.randn(1, 5, 8)
    y = x.clone()
    y[:, -1] += 3
    same = torch.allclose(causal_attention(x)[:, :-1], causal_attention(y)[:, :-1], atol=1e-6)
    print("earlier positions unaffected by the last token:", same)
```

**Output of the corrected program**

```text
earlier positions unaffected by the last token: True
```

**Explanation**

1. The mask is upper triangular, so each token sees itself and the future: the model can copy the answer, which gives a near-zero loss. 2. The softmax runs over the wrong axis, and masking happens after it, so the weights of a row do not sum to one. Mask with minus infinity first and normalise over the last axis. The change-the-future test is the standard unit test for any causal layer.

## 6. Baseline versus transformer report

*Implementation task*

**Model answer**

Split once with stratification, remove duplicates first and fix the seed. For the baseline, use word 1–2-grams with sublinear term frequency and tune C. For the encoder, tokenise with truncation, use a learning rate near 2e-5 for 2–4 epochs and select by validation macro F1. Measure latency with single requests after warm-up, not with batches only. In the error analysis, separate label noise, ambiguity, negation or long-text truncation, and missing knowledge. Recommend the baseline when the gap is small, and describe the event that would change the decision, such as more languages or paraphrased inputs.

**Explanation**

The exercise trains the habit of buying complexity only with evidence.

## 7. The multilingual cost surprise

*Scenario*

**Model answer**

The tokeniser splits Hindi, Tamil or Arabic into more tokens per word than English, so equal conversations cost more, and the same history fills the context window or the token-based trimming limit earlier, which looks like forgetting. Measure tokens per word and per conversation by language with the model's own tokeniser. Options: choose a model whose tokeniser handles these languages better and compare quality and price per conversation instead of per token; summarise older turns instead of truncating them; shorten system prompts and cache the stable prefix; route simple intents to a small model; adjust pricing or limits by tokens. Avoid translating everything to English without testing, because names, tone and code-switching can be damaged. Add an evaluation set per language, since quality may differ as well as cost.

**Explanation**

Tokens, not words, are the unit of cost, latency and memory. Any product that spans languages needs dashboards by language.

## 8. Pick the model family

*Design decision*

**Model answer**

Topic tags: an encoder with a multi-label head (sigmoid outputs), cheap and consistent, with per-topic thresholds. Related articles: a sentence-embedding encoder with vectors stored once per article; combine with recency and topic filters. Teaser: a decoder-only instruction model, run once at publishing time and reviewed by an editor, so latency is irrelevant and caching is trivial. Questions: a decoder-only model with the article in the context; no vector search is needed if one article fits the window. Shared: the article text pipeline, one embedding per article used for related articles and as features for tagging, and one evaluation set. Do not use one large model for all four simply because it can: tagging and similarity run at high volume and need stable results.

**Explanation**

Matching the family to the task gives lower cost and more predictable behaviour, and generation is used only where text must be written.
