from exercise import align, cer, wer


def test_worked_examples():
    assert wer("book a table for two", "book table for too") == 0.4
    assert cer("invoice", "1nvoice") == 0.1429


def test_operation_counts():
    assert align("book a table for two".split(), "book table for too".split()) == (1, 1, 0)
    assert align([], ["a", "b"]) == (0, 0, 2)
    assert align(["a", "b"], []) == (0, 2, 0)


def test_case_and_punctuation_do_not_count_as_word_errors():
    assert wer("Hello, World!", "hello world") == 0.0


def test_rate_can_exceed_one():
    assert wer("yes", "yes I think so") == 3.0


def test_empty_reference():
    assert wer("", "") == 0.0 and wer("", "noise") == 1.0
