import pytest
from exercise import kv_cache_gb, monthly_cost, weights_gb


def test_plain_cost():
    assert monthly_cost(100_000, 2000, 300, 1.0, 4.0) == 320.0


def test_cache_lowers_input_cost_only():
    assert monthly_cost(100_000, 2000, 300, 1.0, 4.0, cached_fraction=0.5) == 230.0


def test_retries_increase_everything():
    assert monthly_cost(100_000, 2000, 300, 1.0, 4.0, retry_rate=0.1) == 352.0


def test_invalid_fraction():
    with pytest.raises(ValueError):
        monthly_cost(1, 1, 1, 1, 1, cached_fraction=1.5)


def test_memory():
    assert weights_gb(7, 16) == 14.0
    assert weights_gb(70, 4) == 35.0
    assert kv_cache_gb(32, 8, 128, 8000, 1) == 1.049


def test_cache_scales_with_batch():
    assert kv_cache_gb(32, 8, 128, 1000, 10) == pytest.approx(10 * kv_cache_gb(32, 8, 128, 1000, 1), abs=0.01)
