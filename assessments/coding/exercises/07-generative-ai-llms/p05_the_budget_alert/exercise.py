"""The budget alert that never fired (task 07.p05)

The problem is described in assessments/coding/07-generative-ai-llms.md
"""
class CostGuard:
    def __init__(self, budget, price_in, price_out):
        self.budget, self.price_in, self.price_out = budget, price_in, price_out
        self.spent = 0

    def allow(self):
        return self.spent <= self.budget

    def record(self, usage):
        cost = usage["input"] * self.price_in + usage["output"] * self.price_in
        self.spent = cost / 1_000_000


if __name__ == "__main__":
    guard = CostGuard(50.0, price_in=1.0, price_out=5.0)
    calls = 0
    while guard.allow() and calls < 100_000:
        guard.record({"input": 2000, "output": 800, "reasoning": 1200})
        calls += 1
    print(calls)
