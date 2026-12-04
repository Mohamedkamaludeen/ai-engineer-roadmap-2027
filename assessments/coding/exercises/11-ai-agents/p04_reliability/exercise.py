"""Reliability arithmetic (task 11.p04)

The problem is described in assessments/coding/11-ai-agents.md
"""
def chain(p, n):
    return p ** n


def with_retry(p, detect):
    """A failed step is noticed with probability `detect` and tried once more."""
    return p + (1 - p) * detect * p


print("10 steps at 95%:          ", round(chain(0.95, 10), 3))
print("5 steps at 95%:           ", round(chain(0.95, 5), 3))
print("10 steps, retry, detect 0%:", round(chain(with_retry(0.95, 0.0), 10), 3))
print("10 steps, retry, detect 80%:", round(chain(with_retry(0.95, 0.8), 10), 3))
print("best of 3 votes at 80%:   ", round(0.8**3 + 3 * 0.8**2 * 0.2, 3))
agents, per_agent = 4, 0.9
print("4 agents, all must succeed:", round(per_agent**agents, 3))
