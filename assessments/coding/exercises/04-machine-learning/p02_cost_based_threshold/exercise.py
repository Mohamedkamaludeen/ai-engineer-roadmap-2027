"""Cost-based threshold (task 04.p02)

The problem is described in assessments/coding/04-machine-learning.md
"""
def best_threshold(y_true, scores, cost_fp, cost_fn):
    raise NotImplementedError


if __name__ == "__main__":
    labels = [0, 0, 0, 1, 0, 1, 0, 1, 1, 1]
    scores = [0.05, 0.12, 0.2, 0.28, 0.33, 0.41, 0.55, 0.62, 0.8, 0.93]
    for fp, fn in [(1, 1), (1, 10), (10, 1)]:
        threshold, cost = best_threshold(labels, scores, fp, fn)
        print(f"cost_fp={fp:<3} cost_fn={fn:<3} -> threshold={threshold} cost={cost}")
