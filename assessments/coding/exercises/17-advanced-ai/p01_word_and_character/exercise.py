"""Word and character error rate with alignment (task 17.p01)

The problem is described in assessments/coding/17-advanced-ai.md
"""
import re


def align(reference, hypothesis):
    raise NotImplementedError


def wer(reference, hypothesis):
    raise NotImplementedError


def cer(reference, hypothesis):
    raise NotImplementedError


if __name__ == "__main__":
    pairs = [
        ("please transfer 250 to account 4417", "please transfer 215 to account 4417"),
        ("the meeting is on Tuesday", "um the meeting is on on Tuesday"),
    ]
    for reference, hypothesis in pairs:
        s, d, i = align(reference.lower().split(), hypothesis.lower().split())
        print(f"WER {wer(reference, hypothesis):.2f}  substitutions={s} deletions={d} insertions={i}")
