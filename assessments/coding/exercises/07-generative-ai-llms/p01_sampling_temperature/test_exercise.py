import math
import random

import pytest
from exercise import distribution, sample

LOGITS = [math.log(p) for p in (0.5, 0.3, 0.15, 0.05)]


def test_plain_softmax():
    assert distribution(LOGITS) == pytest.approx([0.5, 0.3, 0.15, 0.05])


def test_greedy_and_ties():
    assert distribution([1.0, 3.0, 3.0], temperature=0) == [0.0, 1.0, 0.0]


def test_low_temperature_sharpens():
    assert distribution(LOGITS, 0.5)[0] > 0.5 > distribution(LOGITS, 2.0)[0]


def test_top_k():
    assert distribution(LOGITS, top_k=2) == pytest.approx([0.625, 0.375, 0, 0])


def test_top_p_keeps_smallest_sufficient_set():
    assert distribution(LOGITS, top_p=0.8) == pytest.approx([0.625, 0.375, 0, 0])
    assert distribution(LOGITS, top_p=0.81)[2] > 0
    assert distribution(LOGITS, top_p=0.01) == pytest.approx([1, 0, 0, 0])


def test_combined():
    assert distribution(LOGITS, top_k=3, top_p=0.5) == pytest.approx([1, 0, 0, 0])


def test_large_logits_do_not_overflow():
    assert sum(distribution([1000.0, 999.0, -1000.0])) == pytest.approx(1.0)


def test_sample_frequencies():
    rng = random.Random(0)
    draws = [sample([0.7, 0.0, 0.3], rng) for _ in range(5000)]
    assert 1 not in draws
    assert draws.count(0) / 5000 == pytest.approx(0.7, abs=0.03)
