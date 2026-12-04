from exercise import TfIdfIndex

DOCS = [
    "Reset your password from the account page",
    "Invoices are sent on the first day of the month",
    "Change the password policy for your team",
]


def test_relevant_documents_first():
    assert [i for i, _ in TfIdfIndex(DOCS).search("password reset")] == [0, 2]


def test_rare_terms_outweigh_common_ones():
    assert TfIdfIndex(DOCS).search("the invoices")[0][0] == 1


def test_identical_text_scores_one():
    assert TfIdfIndex(DOCS).search(DOCS[1], 1) == [(1, 1.0)]


def test_unknown_terms():
    assert TfIdfIndex(DOCS).search("kubernetes") == []


def test_k_limits_results():
    assert len(TfIdfIndex(DOCS).search("the", k=2)) == 2
