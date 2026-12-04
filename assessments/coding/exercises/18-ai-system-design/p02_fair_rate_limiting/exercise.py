"""Fair rate limiting for tenants (task 18.p02)

The problem is described in assessments/coding/18-ai-system-design.md
"""
import math


class TokenBudget:
    def __init__(self, clock):
        raise NotImplementedError

    def configure(self, tenant, per_minute, burst):
        raise NotImplementedError

    def reserve(self, tenant, estimate):
        raise NotImplementedError

    def settle(self, reservation_id, actual):
        raise NotImplementedError


if __name__ == "__main__":
    now = [0.0]
    budget = TokenBudget(lambda: now[0])
    budget.configure("startup", per_minute=6_000, burst=4_000)
    budget.configure("bank", per_minute=60_000, burst=20_000)
    ok, first = budget.reserve("startup", 3_500)
    print("startup 3500:", ok)
    print("startup 3500 again:", budget.reserve("startup", 3_500))
    print("bank is unaffected:", budget.reserve("bank", 15_000)[0])
    budget.settle(first, 1_200)
    print("after settling with 1200 real tokens:", budget.reserve("startup", 2_500)[0])
