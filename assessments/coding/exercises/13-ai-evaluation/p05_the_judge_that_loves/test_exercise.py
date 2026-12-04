from exercise import biased_judge, compare

Q = lambda n, o: ({"quality": n}, {"quality": o})


def test_equal_quality_is_a_tie():
    assert compare([Q(5, 5)] * 4, biased_judge) == {"win": 0, "loss": 0, "tie": 4}


def test_clear_differences():
    assert compare([Q(8, 5), Q(2, 6)], biased_judge) == {"win": 1, "loss": 1, "tie": 0}


def test_swapping_systems_mirrors_the_result():
    pairs = [Q(8, 5), Q(5, 5), Q(3, 6)]
    swapped = [(o, n) for n, o in pairs]
    a, b = compare(pairs, biased_judge), compare(swapped, biased_judge)
    assert (a["win"], a["loss"], a["tie"]) == (b["loss"], b["win"], b["tie"])
