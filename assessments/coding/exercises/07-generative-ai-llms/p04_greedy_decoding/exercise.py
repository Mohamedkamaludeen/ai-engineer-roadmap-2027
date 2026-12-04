"""Greedy decoding from a toy model (task 07.p04)

The problem is described in assessments/coding/07-generative-ai-llms.md
"""
from collections import Counter, defaultdict

text = "the cat sat on the mat . the cat ate the fish . the dog sat on the cat ."
words = text.split()
table = defaultdict(Counter)
for a, b in zip(words, words[1:]):
    table[a][b] += 1


def greedy(start, limit, stop=None):
    out = [start]
    while len(out) < limit:
        nxt = table[out[-1]].most_common(1)[0][0]
        if nxt == stop:
            break
        out.append(nxt)
    return " ".join(out)


print(dict(table["the"]))
print(greedy("the", 8, stop="."))
print(greedy("dog", 12))
probability = table["the"]["cat"] / sum(table["the"].values())
print(round(probability, 3))
