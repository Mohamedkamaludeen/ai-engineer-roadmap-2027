"""The attention layer that cheats (task 06.p05)

The problem is described in assessments/coding/06-nlp-transformers.md
"""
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
