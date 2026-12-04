from exercise import near_duplicates

D = lambda *texts: [{"id": i, "text": t} for i, t in enumerate(texts)]


def test_no_self_pairs_and_each_pair_once():
    assert near_duplicates(D("a b c", "a b c")) == [(0, 1)]


def test_symmetric_measure():
    assert near_duplicates(D("a", "a b c d e f")) == []


def test_case_spaces_and_empty():
    assert near_duplicates(D("Hello World", "hello   world", "")) == [(0, 1)]


def test_threshold_is_inclusive():
    assert near_duplicates(D("a b c d", "a b c d e"), 0.8) == [(0, 1)]
