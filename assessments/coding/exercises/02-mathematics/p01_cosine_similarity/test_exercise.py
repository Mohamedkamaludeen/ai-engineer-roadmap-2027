import pytest
from exercise import cosine, top_k


def test_parallel_vectors():
    assert cosine([1, 2], [2, 4]) == pytest.approx(1.0)


def test_orthogonal_and_opposite():
    assert cosine([1, 0], [0, 5]) == pytest.approx(0.0)
    assert cosine([1, 0], [-3, 0]) == pytest.approx(-1.0)


def test_zero_vector_is_safe():
    assert cosine([0, 0], [1, 1]) == 0.0


def test_length_mismatch():
    with pytest.raises(ValueError):
        cosine([1], [1, 2])


def test_top_k_order_and_ties():
    vectors = [[0, 1], [2, 0], [1, 0], [1, 1]]
    assert top_k([1, 0], vectors, 3) == [(1, 1.0), (2, 1.0), (3, 0.7071)]


def test_k_larger_than_collection():
    assert len(top_k([1, 0], [[1, 0]], 10)) == 1
