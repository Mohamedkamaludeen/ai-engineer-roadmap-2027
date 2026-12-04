"""Speculative decoding arithmetic (task 17.p04)

The problem is described in assessments/coding/17-advanced-ai.md
"""
def accepted(p, k):
    return sum(p**i for i in range(1, k + 1))


def speedup(p, k, draft_cost):
    tokens_per_round = accepted(p, k) + 1
    cost_per_round = 1 + k * draft_cost
    return tokens_per_round / cost_per_round


print("4 drafts at 70%:", round(accepted(0.7, 4), 2), "accepted on average")
for p in (0.3, 0.6, 0.9):
    print(f"acceptance {p:.0%}:", [round(speedup(p, k, 0.1), 2) for k in (2, 4, 8)])
print("expensive draft model:", round(speedup(0.6, 4, 0.4), 2))
