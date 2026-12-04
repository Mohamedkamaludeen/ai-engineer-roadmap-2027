from exercise import load

DATA = ['{"id": 1, "score": 0}', '{"id": 2, "score": 5}', "not json", '{"id": 3}']


def test_zero_scores_are_kept():
    rows, _ = load(DATA)
    assert [r["id"] for r in rows] == [1, 2]


def test_rejects_are_reported_each_time():
    for _ in range(2):
        _, rejects = load(iter(DATA))
        assert len(rejects) == 2
