from exercise import evaluate


def test_random_labels_give_chance_accuracy():
    assert 0.35 <= evaluate() <= 0.65
