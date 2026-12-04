"""Causal multi-head attention (task 06.p02)

The problem is described in assessments/coding/06-nlp-transformers.md
"""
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


if __name__ == "__main__":
    torch.manual_seed(0)
    x = torch.randn(1, 4, 8)
    _, weights = attention(x, x, x, torch.ones(4, 4, dtype=torch.bool).tril())
    print("future weights all zero:", bool((weights.triu(1) == 0).all()))
    print("rows sum to one:", bool(torch.allclose(weights.sum(-1), torch.ones(1, 4))))
    layer = CausalSelfAttention(d_model=64, n_heads=8)
    print("output shape:", tuple(layer(torch.randn(2, 10, 64)).shape))
    print("parameters:", sum(p.numel() for p in layer.parameters()))
