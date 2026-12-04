import pytest
import torch
from exercise import CausalSelfAttention, attention


def test_weights_sum_to_one():
    q = k = v = torch.randn(2, 5, 8)
    out, w = attention(q, k, v)
    assert out.shape == (2, 5, 8) and w.shape == (2, 5, 5)
    assert torch.allclose(w.sum(-1), torch.ones(2, 5))


def test_mask_gives_zero_weight():
    x = torch.randn(1, 4, 8)
    _, w = attention(x, x, x, torch.ones(4, 4, dtype=torch.bool).tril())
    assert torch.all(w.triu(1) == 0)
    assert w[0, 0, 0] == 1


def test_matches_reference():
    x = torch.randn(3, 6, 16)
    expected = torch.nn.functional.scaled_dot_product_attention(x, x, x, is_causal=True)
    mine, _ = attention(x, x, x, torch.ones(6, 6, dtype=torch.bool).tril())
    assert torch.allclose(mine, expected, atol=1e-5)


def test_future_cannot_influence_past():
    torch.manual_seed(0)
    layer = CausalSelfAttention(32, 4)
    x = torch.randn(2, 10, 32)
    changed = x.clone()
    changed[:, 7] += 5
    a, b = layer(x), layer(changed)
    assert torch.allclose(a[:, :7], b[:, :7], atol=1e-5)
    assert not torch.allclose(a[:, 7:], b[:, 7:])


def test_parameter_count_and_validation():
    assert sum(p.numel() for p in CausalSelfAttention(32, 4).parameters()) == 4 * 32 * 32
    with pytest.raises(ValueError):
        CausalSelfAttention(30, 4)
