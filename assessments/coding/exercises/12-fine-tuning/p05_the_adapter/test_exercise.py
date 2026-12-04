import torch
from exercise import training_step
from torch import nn


def setup():
    torch.manual_seed(0)
    return nn.Embedding(20, 8), nn.Linear(8, 8), nn.Linear(8, 20), torch.tensor([[3, 4, 5, 6, 0]]), torch.tensor([[-100, -100, 5, 6, -100]])


def test_base_and_head_stay_frozen():
    base, adapter, head, ids, labels = setup()
    before = base.weight.clone()
    training_step(base, adapter, head, ids, labels, 0)
    assert torch.equal(before, base.weight) and head.weight.grad is None


def test_loss_uses_shifted_answer_tokens_only():
    base, adapter, head, ids, labels = setup()
    with torch.no_grad():
        h = base(ids)
        logp = head(h + adapter(h)).log_softmax(-1)
        expected = -(logp[0, 1, 5] + logp[0, 2, 6]) / 2
    assert abs(training_step(base, adapter, head, ids, labels, 0) - expected.item()) < 1e-5


def test_learns():
    base, adapter, head, ids, labels = setup()
    losses = [training_step(base, adapter, head, ids, labels, 0) for _ in range(200)]
    assert losses[-1] < losses[0] * 0.5
