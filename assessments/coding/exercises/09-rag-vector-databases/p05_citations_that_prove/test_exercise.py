from exercise import verify

S = {"s1": "Refunds are possible within 30 days.", "s2": "Shipping takes two days."}
good = {"claim": "c", "source_id": "s1", "quote": "possible within 30 days"}


def test_accepts_supported():
    assert verify([good], S) == (True, [])


def test_one_bad_claim_rejects():
    for bad in (
        {"claim": "x", "source_id": "s9", "quote": "Refunds are possible"},
        {"claim": "x", "source_id": "s2", "quote": "possible within 30 days"},
        {"claim": "x", "source_id": "s1", "quote": "possible within 300 days"},
        {"claim": "x", "source_id": "s1", "quote": "are"},
    ):
        assert verify([good, bad], S)[0] is False


def test_whitespace_and_case_are_tolerated():
    assert verify([{**good, "quote": "POSSIBLE  within\n30 days"}], S)[0]


def test_empty_answer_is_not_verified():
    assert verify([], S)[0] is False
