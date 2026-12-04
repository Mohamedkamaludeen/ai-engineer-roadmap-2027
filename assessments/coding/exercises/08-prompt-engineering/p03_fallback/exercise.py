"""Fallback with a shared deadline (task 08.p03)

The problem is described in assessments/coding/08-prompt-engineering.md
"""
import asyncio


class Retryable(Exception):
    pass


class Fatal(Exception):
    pass


class AllFailed(Exception):
    pass


async def ask(providers, prompt, deadline, attempts=2):
    raise NotImplementedError


if __name__ == "__main__":
    async def primary(prompt):
        await asyncio.sleep(5)

    async def backup(prompt):
        return f"backup answered: {prompt}"

    print(asyncio.run(ask([("primary", primary), ("backup", backup)], "status?", deadline=0.5)))

    async def rejects(prompt):
        raise Fatal("invalid key")

    try:
        asyncio.run(ask([("primary", rejects), ("backup", rejects)], "status?", deadline=0.5))
    except AllFailed as exc:
        print("all failed:", exc.args[0])
