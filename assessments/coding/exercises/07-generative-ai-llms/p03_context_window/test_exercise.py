import pytest
from exercise import fit_messages

count = lambda text: len(text.split())
M = lambda role, words: {"role": role, "content": " ".join(["w"] * words)}


def test_everything_fits():
    msgs = [M("system", 5), M("user", 5), M("assistant", 5), M("user", 5)]
    assert fit_messages(msgs, 100, count) == msgs


def test_oldest_turns_are_dropped():
    msgs = [M("system", 5), M("user", 10), M("assistant", 10), M("user", 5)]
    assert fit_messages(msgs, 20, count) == [msgs[0], msgs[2], msgs[3]]


def test_no_gaps_in_history():
    msgs = [M("user", 1), M("assistant", 50), M("user", 2), M("assistant", 2), M("user", 2)]
    assert fit_messages(msgs, 10, count) == msgs[2:]


def test_tool_results_stay_with_their_call():
    msgs = [M("user", 2), M("assistant", 2), M("tool", 20), M("tool", 1), M("user", 2)]
    assert fit_messages(msgs, 10, count) == [msgs[4]]
    assert fit_messages(msgs, 25, count) == msgs[1:]


def test_mandatory_too_large():
    with pytest.raises(ValueError):
        fit_messages([M("system", 50), M("user", 50)], 60, count)


def test_empty():
    assert fit_messages([], 10, count) == []
