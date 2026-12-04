"""TF-IDF search engine (task 06.p03)

The problem is described in assessments/coding/06-nlp-transformers.md
"""
import math
import re
from collections import Counter


class TfIdfIndex:
    def __init__(self, documents):
        raise NotImplementedError

    def search(self, query, k=3):
        raise NotImplementedError


if __name__ == "__main__":
    docs = ["GPU memory is full during training", "Training loss becomes NaN", "How to free GPU memory", "Deploy the API to production"]
    index = TfIdfIndex(docs)
    for query in ["gpu memory", "nan loss in training", "vacation policy"]:
        print(query, "->", index.search(query, k=2))
