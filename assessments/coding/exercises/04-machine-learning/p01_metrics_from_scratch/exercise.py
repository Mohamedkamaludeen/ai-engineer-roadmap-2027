"""Metrics from scratch (task 04.p01)

The problem is described in assessments/coding/04-machine-learning.md
"""
def confusion(y_true, y_pred):
    raise NotImplementedError


def report(y_true, y_pred):
    raise NotImplementedError


if __name__ == "__main__":
    truth = [1, 0, 1, 1, 0, 0, 0, 1, 0, 0]
    model = [1, 0, 0, 1, 1, 0, 0, 1, 0, 0]
    print(confusion(truth, model))
    for name, value in report(truth, model).items():
        print(f"{name:10}{value:.4f}")
