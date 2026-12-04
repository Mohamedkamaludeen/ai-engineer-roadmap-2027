import pytest
from exercise import BM25, rrf

DOCS = [
    "The printer shows error E_4412 after the update",
    "How to update the printer driver",
    "Coffee machine cleaning schedule",
    "printer printer printer printer printer printer paper tray and other parts of the machine list",
]


def test_exact_code_wins():
    assert BM25(DOCS).rank("E_4412") == [0]


def test_rare_terms_matter_more():
    assert BM25(DOCS).rank("printer driver")[0] == 1


def test_term_frequency_saturates():
    ranker = BM25(DOCS)
    assert ranker.score({"printer"}, 3) < 3 * ranker.score({"printer"}, 1)


def test_no_match_and_repeated_query_terms():
    ranker = BM25(DOCS)
    assert ranker.rank("vacation") == []
    assert ranker.rank("printer printer") == ranker.rank("printer")


def test_rrf_worked_example():
    assert rrf([["a", "b", "c"], ["c", "a", "d"]]) == ["a", "c", "b", "d"]


def test_rrf_single_and_empty():
    assert rrf([["x", "y"], []]) == ["x", "y"]
    assert rrf([]) == []
