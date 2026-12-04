import numpy as np
import pytest
from exercise import prepare


def image():
    photo = np.zeros((3000, 4000), dtype=int)
    photo[500:540, 2000:2080] = 1
    return photo


def test_all_label_pixels_are_kept():
    assert prepare(image(), (2000, 500, 80, 40)).sum() == 40 * 80


def test_box_at_the_border():
    photo = image()
    photo[0:20, 0:20] = 5
    assert (prepare(photo, (0, 0, 20, 20)) == 5).sum() == 400


def test_large_regions_are_limited():
    assert max(prepare(image(), (0, 0, 4000, 3000)).shape) <= 100


def test_outside():
    with pytest.raises(ValueError):
        prepare(image(), (9000, 9000, 10, 10))
