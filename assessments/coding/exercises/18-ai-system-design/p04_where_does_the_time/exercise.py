"""Where does the time go? (task 18.p04)

The problem is described in assessments/coding/18-ai-system-design.md
"""
def ttft(rewrite, embed, search, rerank, prompt_tokens, cached=0, prefill_per_second=10_000, parallel=False):
    retrieval = max(embed + search, 0.12) if parallel else embed + search + 0.12
    return round(rewrite + retrieval + rerank + (prompt_tokens - cached) / prefill_per_second, 2)


base = dict(rewrite=0.6, embed=0.05, search=0.08, rerank=0.45, prompt_tokens=14_000)
print("baseline:                  ", ttft(**base))
print("parallel keyword + vector: ", ttft(**base, parallel=True))
print("skip rewrite on first turn:", ttft(**{**base, "rewrite": 0.0}))
print("half the passages:         ", ttft(**{**base, "prompt_tokens": 7_500, "rerank": 0.45}))
print("cache 6,000 prefix tokens: ", ttft(**base, cached=6_000))
print("all together:              ", ttft(**{**base, "rewrite": 0.0, "prompt_tokens": 7_500}, cached=6_000, parallel=True))
