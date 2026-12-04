"""The judge that loves everything (task 13.p05)

The problem is described in assessments/coding/13-ai-evaluation.md
"""
def biased_judge(first, second):
    """Stand-in for an LLM judge that prefers the first answer unless the second is clearly better."""
    return "first" if first["quality"] >= second["quality"] - 1 else "second"


def compare(pairs, judge):
    wins = 0
    for new, old in pairs:
        if judge(new, old) == "first":
            wins += 1
    return wins / len(pairs)


if __name__ == "__main__":
    pairs = [({"quality": 5}, {"quality": 5}), ({"quality": 4}, {"quality": 5}), ({"quality": 7}, {"quality": 5})]
    print(compare(pairs, biased_judge))
