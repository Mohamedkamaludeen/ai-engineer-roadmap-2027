"""Byte-pair encoding from scratch (task 06.p01)

The problem is described in assessments/coding/06-nlp-transformers.md
"""
def train_bpe(words, merges):
    raise NotImplementedError


def encode(word, merge_list):
    raise NotImplementedError


if __name__ == "__main__":
    corpus = {"token": 8, "tokens": 5, "tokeniser": 4, "broken": 3, "spoken": 2}
    merges = train_bpe(corpus, 6)
    print(merges)
    for word in ["tokens", "tokenise", "awoken", "cat"]:
        print(word, encode(word, merges))
