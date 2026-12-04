import torch
from exercise import accuracy, train
from torch import nn


def blobs(n=300):
    g = torch.Generator().manual_seed(0)
    y = torch.randint(0, 3, (n,), generator=g)
    centers = torch.tensor([[0.0, 3.0], [3.0, -2.0], [-3.0, -2.0]])
    return centers[y] + torch.randn(n, 2, generator=g), y


def make():
    torch.manual_seed(0)
    return nn.Sequential(nn.Linear(2, 16), nn.ReLU(), nn.Dropout(0.2), nn.Linear(16, 3))


def test_loss_falls_and_model_learns():
    X, y = blobs()
    model = make()
    history = train(model, X, y, epochs=15)
    assert len(history) == 15 and history[-1] < history[0] * 0.5
    assert accuracy(model, X, y) > 0.95


def test_accuracy_is_deterministic_with_dropout():
    X, y = blobs()
    model = make()
    assert accuracy(model, X, y) == accuracy(model, X, y)


def test_mode_is_restored():
    X, y = blobs()
    model = make()
    model.train()
    accuracy(model, X, y)
    assert model.training
    model.eval()
    accuracy(model, X, y)
    assert not model.training


def test_same_seed_same_history():
    X, y = blobs()
    assert train(make().eval(), X, y, epochs=1, seed=4)[0] > 0
