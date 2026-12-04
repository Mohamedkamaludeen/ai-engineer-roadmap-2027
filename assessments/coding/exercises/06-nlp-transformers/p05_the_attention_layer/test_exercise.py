import torch
from exercise import causal_attention


def test_no_future_leak():
    torch.manual_seed(1)
    x = torch.randn(2, 6, 8)
    y = x.clone()
    y[:, 4:] += 2
    assert torch.allclose(causal_attention(x)[:, :4], causal_attention(y)[:, :4], atol=1e-5)


def test_first_position_attends_only_to_itself():
    x = torch.randn(1, 4, 8)
    assert torch.allclose(causal_attention(x)[:, 0], x[:, 0], atol=1e-5)
