import pytest
from exercise import conv_out, summarise


def test_conv_sizes():
    assert conv_out(32, 3, 1, 1) == 32
    assert conv_out(32, 3, 2, 1) == 16
    assert conv_out(28, 5) == 24


def test_small_cnn():
    rows = summarise((1, 28, 28), [("conv", 16, 3, 1, 1), ("pool", 2), ("flatten",), ("linear", 10)])
    assert rows == [("conv", (16, 28, 28), 160), ("pool", (16, 14, 14), 0),
                    ("flatten", (3136,), 0), ("linear", (10,), 31370)]


def test_mlp():
    rows = summarise((784,), [("linear", 128), ("linear", 10)])
    assert sum(r[2] for r in rows) == 101770


def test_errors():
    with pytest.raises(ValueError):
        conv_out(2, 5)
    with pytest.raises(ValueError):
        summarise((1, 8, 8), [("linear", 3)])
