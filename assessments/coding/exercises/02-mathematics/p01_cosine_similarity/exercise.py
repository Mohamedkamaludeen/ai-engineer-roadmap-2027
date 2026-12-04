"""Cosine similarity and top-k (task 02.p01)

The problem is described in assessments/coding/02-mathematics.md
"""
def cosine(a, b):
    raise NotImplementedError


def top_k(query, vectors, k):
    raise NotImplementedError


if __name__ == "__main__":
    documents = {"cats": [0.9, 0.1, 0.0], "dogs": [0.8, 0.3, 0.1], "finance": [0.0, 0.2, 0.95]}
    names = list(documents)
    for index, score in top_k([1.0, 0.2, 0.0], list(documents.values()), k=2):
        print(f"{names[index]:8} {score:.4f}")
