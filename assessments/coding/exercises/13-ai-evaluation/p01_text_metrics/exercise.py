"""Text metrics: normalised match and token F1 (task 13.p01)

The problem is described in assessments/coding/13-ai-evaluation.md
"""
def normalise(text):
    raise NotImplementedError


def exact_match(prediction, references):
    raise NotImplementedError


def token_f1(prediction, references):
    raise NotImplementedError


def numeric_match(prediction, expected, tolerance=0.01):
    raise NotImplementedError


if __name__ == "__main__":
    pairs = [("The limit is 50 MB", "The limit is 20 MB"), ("30 days", "thirty days"), ("Paris, France", "paris france")]
    for prediction, reference in pairs:
        print(f"{prediction!r:22} {reference!r:22} exact={exact_match(prediction, [reference])} f1={token_f1(prediction, [reference])}")
