import numpy as np
from exercise import forward, grads, init, loss

rng = np.random.default_rng(1)
X = rng.normal(size=(12, 3))
y = rng.integers(0, 4, size=12)


def test_probabilities_are_valid():
    hidden, probs = forward(init(3, 5, 4), X)
    assert hidden.shape == (12, 5) and probs.shape == (12, 4)
    assert np.allclose(probs.sum(axis=1), 1) and (probs > 0).all()


def test_initial_loss_is_close_to_uniform():
    params = {k: v * 0 for k, v in init(3, 5, 4).items()}
    assert abs(loss(params, X, y) - np.log(4)) < 1e-9


def test_gradients_match_finite_differences():
    params, eps = init(3, 5, 4), 1e-5
    analytic = grads(params, X, y)
    for name, value in params.items():
        for index in np.ndindex(value.shape):
            old = value[index]
            value[index] = old + eps
            up = loss(params, X, y)
            value[index] = old - eps
            down = loss(params, X, y)
            value[index] = old
            assert abs((up - down) / (2 * eps) - analytic[name][index]) < 1e-6


def test_stable_with_huge_logits():
    params = init(3, 5, 4)
    params["W2"] *= 1e4
    assert np.isfinite(forward(params, X)[1]).all()


def test_learns_xor():
    xs, ys = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], float), np.array([0, 1, 1, 0])
    params = init(2, 8, 2, seed=3)
    for _ in range(2000):
        for name, g in grads(params, xs, ys).items():
            params[name] -= 0.5 * g
    assert (forward(params, xs)[1].argmax(axis=1) == ys).all()
