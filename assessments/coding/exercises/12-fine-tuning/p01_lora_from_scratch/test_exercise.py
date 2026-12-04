import torch
from exercise import LoRALinear, apply_lora
from torch import nn


class Net(nn.Module):
    def __init__(self):
        super().__init__()
        self.q_proj = nn.Linear(32, 32)
        self.v_proj = nn.Linear(32, 32)
        self.head = nn.Linear(32, 2)

    def forward(self, x):
        return self.head(torch.relu(self.q_proj(x)) + self.v_proj(x))


def test_identity_at_start():
    torch.manual_seed(0)
    net, x = Net(), torch.randn(4, 32)
    before = net(x)
    apply_lora(net, {"q_proj", "v_proj"}, r=4)
    assert torch.allclose(net(x), before)


def test_parameter_counts():
    net = Net()
    total_before = sum(p.numel() for p in net.parameters())
    trainable, total = apply_lora(net, {"q_proj", "v_proj"}, r=4)
    assert trainable == 2 * 4 * (32 + 32) and total == total_before + trainable


def test_only_adapters_change_and_learning_works():
    torch.manual_seed(0)
    net = Net()
    X = torch.randn(256, 32)
    y = (X[:, 0] > 0).long()
    apply_lora(net, {"q_proj", "v_proj"}, r=4)
    frozen = net.q_proj.base.weight.clone()
    head = net.head.weight.clone()
    opt = torch.optim.AdamW([p for p in net.parameters() if p.requires_grad], lr=1e-2)
    first = None
    for _ in range(150):
        loss = nn.functional.cross_entropy(net(X), y)
        first = first or loss.item()
        opt.zero_grad()
        loss.backward()
        opt.step()
    assert loss.item() < first * 0.3
    assert torch.equal(frozen, net.q_proj.base.weight) and torch.equal(head, net.head.weight)


def test_merge_is_equivalent():
    layer = LoRALinear(nn.Linear(8, 5), r=2, alpha=4)
    layer.B.data.normal_()
    x = torch.randn(3, 8)
    merged = layer.merge()
    assert type(merged) is nn.Linear and torch.allclose(merged(x), layer(x), atol=1e-5)
