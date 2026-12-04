from exercise import encode, train_bpe

WORDS = {"low": 5, "lower": 2, "newest": 6, "widest": 3}


def test_first_merges():
    assert train_bpe(WORDS, 3) == [("e", "s"), ("es", "t"), ("l", "o")]


def test_encode_known_and_unknown_words():
    merges = train_bpe(WORDS, 4)
    assert encode("lowest", merges) == ["low", "est"]
    assert encode("xyz", merges) == ["x", "y", "z"]


def test_pieces_always_rebuild_the_word():
    merges = train_bpe(WORDS, 10)
    for word in ["newest", "slowest", "a", ""]:
        assert "".join(encode(word, merges)) == word


def test_stops_when_nothing_to_merge():
    assert train_bpe({"ab": 1}, 50) == [("a", "b")]


def test_no_overlapping_merges():
    assert encode("aaa", [("a", "a")]) == ["aa", "a"]
