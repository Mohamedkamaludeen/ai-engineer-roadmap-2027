"""Shapes through a tiny transformer (task 06.p04)

The problem is described in assessments/coding/06-nlp-transformers.md
"""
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
