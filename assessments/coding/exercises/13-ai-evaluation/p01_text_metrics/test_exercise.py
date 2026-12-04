from exercise import exact_match, normalise, numeric_match, token_f1


def test_normalise():
    assert normalise("The  Answer, is: an Apple!") == "answer is apple"


def test_exact_match_any_reference():
    assert exact_match("The Nile.", ["Amazon", "nile"]) == 1.0
    assert exact_match("Nile river", ["nile"]) == 0.0


def test_f1_worked_example():
    assert token_f1("within thirty days", ["thirty days after delivery"]) == 0.5714


def test_f1_multiset_and_best_reference():
    assert token_f1("go go go", ["go"]) == 0.5
    assert token_f1("x y", ["z", "x y"]) == 1.0


def test_f1_empty():
    assert token_f1("", [""]) == 1.0 and token_f1("", ["a word"]) == 0.0


def test_numbers():
    assert numeric_match("Total: €1,200.00", 1200)
    assert numeric_match("-3.5 degrees", -3.5)
    assert not numeric_match("1,201", 1200) and not numeric_match("unknown", 0)
