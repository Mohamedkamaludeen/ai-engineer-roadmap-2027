import itertools

import pytest
from exercise import batched_by_size


def test_respects_item_limit():
    assert list(batched_by_size(["a"] * 5, 2, 100)) == [["a", "a"], ["a", "a"], ["a"]]


def test_respects_character_limit():
    assert list(batched_by_size(["aaa", "bbb", "c"], 10, 4)) == [["aaa"], ["bbb", "c"]]


def test_exact_fit_is_allowed():
    assert list(batched_by_size(["aa", "bb"], 10, 4)) == [["aa", "bb"]]


def test_empty_input_yields_nothing():
    assert list(batched_by_size([], 3, 10)) == []


def test_is_lazy_on_infinite_input():
    endless = ("x" for _ in itertools.count())
    assert next(batched_by_size(endless, 3, 10)) == ["x", "x", "x"]


def test_oversized_text_raises():
    with pytest.raises(ValueError):
        list(batched_by_size(["toolong"], 5, 3))
