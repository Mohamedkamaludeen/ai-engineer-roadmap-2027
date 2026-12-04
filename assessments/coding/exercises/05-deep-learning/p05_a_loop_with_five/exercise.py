"""A loop with five bugs (task 05.p05)

The problem is described in assessments/coding/05-deep-learning.md
"""
import torch
from torch import nn


def run():
    torch.manual_seed(0)
    X = torch.randn(512, 10)
    y = (X[:, :5].sum(dim=1) > 0).long()
    model = nn.Sequential(nn.Linear(10, 32), nn.Linear(32, 2), nn.Softmax(dim=0))
    optimizer = torch.optim.SGD(model.parameters(), lr=10.0)
    criterion = nn.CrossEntropyLoss()
    for epoch in range(30):
        order = torch.randperm(512)
        for i in range(0, 512, 64):
            batch = X[order[i:i + 64]]
            target = y[i:i + 64]
            loss = criterion(model(batch), target)
            loss.backward()
            optimizer.step()
    with torch.no_grad():
        return (model(X).argmax(dim=1) == y).float().mean().item()


if __name__ == "__main__":
    print(run())
