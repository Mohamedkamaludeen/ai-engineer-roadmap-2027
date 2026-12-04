"""Streaming batches with a generator (task 01.p02)

The problem is described in assessments/coding/01-python.md
"""
from collections.abc import Iterable, Iterator


def batched_by_size(texts: Iterable[str], max_items: int, max_chars: int) -> Iterator[list[str]]:
    raise NotImplementedError
    yield []


if __name__ == "__main__":
    docs = ["alpha", "beta", "gamma", "delta", "epsilon"]
    for number, batch in enumerate(batched_by_size(docs, max_items=3, max_chars=12), start=1):
        print(number, batch, sum(map(len, batch)))
