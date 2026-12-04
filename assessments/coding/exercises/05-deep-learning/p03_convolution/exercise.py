"""Convolution arithmetic and parameter counting (task 05.p03)

The problem is described in assessments/coding/05-deep-learning.md
"""
def conv_out(size, kernel, stride=1, padding=0):
    raise NotImplementedError


def summarise(input_shape, layers):
    raise NotImplementedError


if __name__ == "__main__":
    layers = [("conv", 32, 3, 1, 1), ("pool", 2), ("conv", 64, 3, 1, 1), ("pool", 2), ("flatten",), ("linear", 10)]
    total = 0
    for name, shape, params in summarise((3, 32, 32), layers):
        total += params
        print(f"{name:8}{str(shape):16}{params:>8,}")
    print(f"total {total:,}")
