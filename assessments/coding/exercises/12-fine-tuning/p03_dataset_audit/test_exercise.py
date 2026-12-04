from exercise import audit

T = lambda p, a="x": {"prompt": p, "answer": a}


def test_clean():
    assert audit([T("How do I reset it")], [T("Where is my invoice")]) == {
        "duplicates": 0, "conflicts": [], "exact_leaks": [], "near_leaks": [], "empty": 0}


def test_duplicates_and_conflicts():
    r = audit([T("Reset it", "a"), T("reset  IT", "a"), T("RESET it", "b")], [])
    assert r["duplicates"] == 2 and r["conflicts"] == ["reset it"]


def test_exact_and_near_leaks():
    train = [T("please tell me how i can reset my account password today")]
    test = [T("Please tell me how I can reset my account password today"),
            T("please tell me how i can reset my account password today now"),
            T("what is the weather")]
    r = audit(train, test)
    assert r["exact_leaks"] == [0] and r["near_leaks"] == [1]


def test_short_prompts_and_empty_answers():
    r = audit([T("hi", " ")], [T("hello")])
    assert r["empty"] == 1 and r["near_leaks"] == []
