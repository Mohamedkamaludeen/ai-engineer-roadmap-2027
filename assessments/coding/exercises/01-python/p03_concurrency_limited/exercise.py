"""Concurrency-limited async calls with retry (task 01.p03)

The problem is described in assessments/coding/01-python.md
"""
import asyncio


class TransientError(Exception):
    pass


async def gather_limited(funcs, limit, retries=2):
    raise NotImplementedError


if __name__ == "__main__":
    attempts = {"b": 0}

    async def a():
        return "A done"

    async def b():
        attempts["b"] += 1
        if attempts["b"] < 2:
            raise TransientError("rate limited")
        return f"B done after {attempts['b']} attempts"

    async def c():
        raise ValueError("bad request")

    for item in asyncio.run(gather_limited([a, b, c], limit=2)):
        print(repr(item))
