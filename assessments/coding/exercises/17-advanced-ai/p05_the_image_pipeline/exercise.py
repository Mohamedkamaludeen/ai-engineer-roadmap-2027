"""The image pipeline that loses the details (task 17.p05)

The problem is described in assessments/coding/17-advanced-ai.md
"""
import numpy as np


def downscale(image, max_side):
    step = max(1, int(np.ceil(max(image.shape) / max_side)))
    return image[::step, ::step]


def prepare(image, box, max_side=100):
    """box = (x, y, width, height) in pixels of the original image."""
    small = downscale(image, max_side)
    x, y, w, h = box
    return small[x:x + w, y:y + h]
