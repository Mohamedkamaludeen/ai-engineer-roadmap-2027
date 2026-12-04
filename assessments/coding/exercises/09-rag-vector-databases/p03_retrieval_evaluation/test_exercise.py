from exercise import evaluate

RESULTS = {"q1": ["a", "x", "b"], "q2": ["x", "y", "c"], "q3": ["x", "x", "d"], "q4": ["x"]}
CASES = [
    {"query": "q1", "relevant": {"a", "b"}, "type": "code"},
    {"query": "q2", "relevant": {"c"}, "type": "paraphrase"},
    {"query": "q4", "relevant": set(), "type": "code"},
]


def test_single_case():
    report = evaluate(CASES[:1], RESULTS.get, 3)
    assert report["overall"] == {"n": 1, "recall": 1.0, "precision": 0.667, "mrr": 1.0, "ndcg": 0.92}


def test_types_and_unanswerable():
    report = evaluate(CASES, RESULTS.get, 3)
    assert report["unanswerable"] == 1
    assert report["code"]["n"] == 1
    assert report["paraphrase"]["mrr"] == 0.333
    assert report["overall"]["mrr"] == 0.667


def test_depth_changes_recall():
    assert evaluate(CASES[1:2], RESULTS.get, 2)["overall"]["recall"] == 0.0


def test_duplicates_count_once():
    case = [{"query": "q3", "relevant": {"d"}, "type": "t"}]
    assert evaluate(case, RESULTS.get, 2)["overall"]["mrr"] == 0.5


def test_perfect_ranking():
    case = [{"query": "q", "relevant": {"a", "b"}, "type": "t"}]
    assert evaluate(case, lambda q: ["b", "a", "z"], 2)["overall"]["ndcg"] == 1.0
