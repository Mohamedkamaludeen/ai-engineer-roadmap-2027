"""A complete PyTorch training loop (task 05.p02)

The problem is described in assessments/coding/05-deep-learning.md
"""
import torch
from torch import nn
from torch.utils.data import DataLoader, TensorDataset


def train(model, X, y, epochs=20, batch_size=32, lr=1e-2, seed=0):
    raise NotImplementedError


def accuracy(model, X, y):
    raise NotImplementedError


if __name__ == "__main__":
    torch.manual_seed(0)
    X = torch.randn(400, 2)
    y = (X[:, 0] * X[:, 1] > 0).long()
    model = nn.Sequential(nn.Linear(2, 32), nn.ReLU(), nn.Linear(32, 2))
    before = accuracy(model, X, y)
    history = train(model, X, y, epochs=40)
    print("epochs:", len(history))
    print("loss fell by more than half:", history[-1] < history[0] / 2)
    print("accuracy improved to above 0.95:", before < 0.95 < accuracy(model, X, y))
