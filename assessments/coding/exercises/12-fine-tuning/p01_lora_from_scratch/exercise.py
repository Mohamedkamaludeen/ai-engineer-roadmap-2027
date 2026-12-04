"""LoRA from scratch (task 12.p01)

The problem is described in assessments/coding/12-fine-tuning.md
"""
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


if __name__ == "__main__":
    class Block(nn.Module):
        def __init__(self, d=256):
            super().__init__()
            self.q_proj, self.v_proj, self.ff = nn.Linear(d, d), nn.Linear(d, d), nn.Linear(d, 4 * d)
        def forward(self, x):
            return self.ff(self.q_proj(x) + self.v_proj(x))

    for rank in (4, 16):
        trainable, total = apply_lora(Block(), {"q_proj", "v_proj"}, r=rank)
        print(f"rank {rank:2}: {trainable:,} of {total:,} parameters trainable ({trainable / total:.2%})")
