"""Create the image dataset (24 x 24 grey images of five shapes). Needs numpy.

Usage:  python data/make_data.py
Writes data/train.npz (images, labels) and data/test.npz and data/field.npz (images only).
"field" simulates photos from another camera: rotated, darker and noisier.
"""
from pathlib import Path

import numpy as np

CLASSES = ["circle", "square", "triangle", "cross", "ring"]
SIZE = 24


def draw(kind, rng, angle_limit, contrast, noise):
    y, x = np.mgrid[0:SIZE, 0:SIZE].astype(float)
    cx, cy = rng.uniform(9, 15, 2)
    r = rng.uniform(5.0, 8.0)
    angle = rng.uniform(-angle_limit, angle_limit)
    u = (x - cx) * np.cos(angle) + (y - cy) * np.sin(angle)
    v = -(x - cx) * np.sin(angle) + (y - cy) * np.cos(angle)
    d = np.hypot(u, v)
    shape = {
        "circle": d <= r, "square": np.maximum(abs(u), abs(v)) <= r * 0.85, "triangle": (v <= r * 0.75) & (v >= -r + 1.75 * abs(u)),
        "cross": (np.minimum(abs(u), abs(v)) <= r * 0.28) & (np.maximum(abs(u), abs(v)) <= r), "ring": (d <= r) & (d >= r * 0.55),
    }[kind]
    background = rng.uniform(0.1, 0.35)
    image = background + shape * rng.uniform(*contrast)
    return np.clip(image + rng.normal(0, noise, image.shape), 0, 1)


def make(n, seed, angle_limit=0.25, contrast=(0.35, 0.6), noise=0.12):
    rng = np.random.default_rng(seed)
    labels = rng.integers(0, len(CLASSES), n)
    images = np.stack([draw(CLASSES[k], rng, angle_limit, contrast, noise) for k in labels])
    return (images * 255).round().astype(np.uint8), labels


SPLITS = {"train": dict(n=2500, seed=501), "test": dict(n=600, seed=502), "field": dict(n=600, seed=503, angle_limit=0.8, contrast=(0.2, 0.4), noise=0.16)}

if __name__ == "__main__":
    folder = Path(__file__).resolve().parent
    for name, settings in SPLITS.items():
        images, labels = make(**settings)
        arrays = {"images": images, **({"labels": labels} if name == "train" else {})}
        np.savez_compressed(folder / f"{name}.npz", **arrays)
        print(name, images.shape)
