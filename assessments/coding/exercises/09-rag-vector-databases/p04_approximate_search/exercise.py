"""Approximate search and filters (task 09.p04)

The problem is described in assessments/coding/09-rag-vector-databases.md
"""
import numpy as np

rng = np.random.default_rng(0)
vectors = rng.normal(size=(4000, 16))
vectors /= np.linalg.norm(vectors, axis=1, keepdims=True)
tenant = np.arange(4000) % 200
centroids = vectors[:4]
lists = (vectors @ centroids.T).argmax(axis=1)
queries = vectors[100:150] + 0.3 * rng.normal(size=(50, 16))


def exact(q, k=10):
    return set(np.argsort(-(vectors @ q))[:k])


def ivf(q, nprobe, k=10):
    probe = np.argsort(-(centroids @ q))[:nprobe]
    ids = np.flatnonzero(np.isin(lists, probe))
    return set(ids[np.argsort(-(vectors[ids] @ q))[:k]])


previous = 0
for nprobe in (1, 2, 4):
    recall = np.mean([len(exact(q) & ivf(q, nprobe)) / 10 for q in queries])
    print(nprobe, "recall higher than before:", bool(recall > previous), "| perfect:", bool(recall == 1.0))
    previous = recall

post = [sum(tenant[i] == 7 for i in exact(q)) for q in queries]
print("queries with no result after post-filtering:", sum(n == 0 for n in post), "of 50")
pre = [len([i for i in np.flatnonzero(tenant == 7)][:10]) for q in queries]
print("results with pre-filtering:", set(pre))
