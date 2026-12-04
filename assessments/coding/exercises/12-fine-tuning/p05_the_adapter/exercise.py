"""The adapter that learned the wrong thing (task 12.p05)

The problem is described in assessments/coding/12-fine-tuning.md
"""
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
