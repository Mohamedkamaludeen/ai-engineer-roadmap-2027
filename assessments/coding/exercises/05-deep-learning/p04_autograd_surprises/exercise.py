"""Autograd surprises (task 05.p04)

The problem is described in assessments/coding/05-deep-learning.md
"""
import torch
from torch import nn

w = torch.tensor(3.0, requires_grad=True)
(w * 2).backward()
(w * 2).backward()
print(w.grad.item())

x = torch.ones(2, 3)
y = x.view(3, 2)
y[0, 0] = 5
print(x[0, 0].item())


class Net(nn.Module):
    def __init__(self):
        super().__init__()
        self.a = nn.Linear(4, 4)
        self.hidden = [nn.Linear(4, 4) for _ in range(3)]


print(sum(p.numel() for p in Net().parameters()))

drop = nn.Dropout(0.5)
drop.eval()
print(drop(torch.ones(4)).tolist())

with torch.no_grad():
    z = w * 5
print(z.requires_grad)
