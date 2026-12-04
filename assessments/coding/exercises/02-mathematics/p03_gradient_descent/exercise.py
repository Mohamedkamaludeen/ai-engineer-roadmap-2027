"""Gradient descent with a numerical check (task 02.p03)

The problem is described in assessments/coding/02-mathematics.md
"""
def loss(w, b, xs, ys):
    return sum((w * x + b - y) ** 2 for x, y in zip(xs, ys)) / len(xs)


def gradients(w, b, xs, ys):
    raise NotImplementedError


def numeric_gradients(w, b, xs, ys, eps=1e-5):
    raise NotImplementedError


def fit(xs, ys, lr=0.05, steps=2000):
    raise NotImplementedError


if __name__ == "__main__":
    xs, ys = [0.0, 1.0, 2.0, 3.0], [1.1, 2.9, 5.2, 6.8]
    for steps in (1, 10, 100, 2000):
        w, b = fit(xs, ys, steps=steps)
        print(f"steps={steps:<5} w={w:.3f} b={b:.3f} loss={loss(w, b, xs, ys):.4f}")
