import pytest
from exercise import plan


def test_stages():
    assert plan({"train": ["clean", "split"], "split": ["clean"], "clean": ["load"], "report": ["train"]}) == [
        ["load"], ["clean"], ["split"], ["train"], ["report"]]


def test_parallel_tasks():
    assert plan({"c": ["a", "b"], "a": [], "b": []}) == [["a", "b"], ["c"]]


def test_cycle():
    with pytest.raises(ValueError, match="cycle: a, b"):
        plan({"a": ["b"], "b": ["a"], "c": []})


def test_self_dependency_and_empty():
    with pytest.raises(ValueError, match="cycle: x"):
        plan({"x": ["x"]})
    assert plan({}) == []


def test_input_unchanged_and_duplicates():
    tasks = {"b": ["a", "a"]}
    assert plan(tasks) == [["a"], ["b"]] and tasks == {"b": ["a", "a"]}
