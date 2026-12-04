"""Code review under time pressure (task 19.p05)

The problem is described in assessments/coding/19-interview-preparation.md
"""
def near_duplicates(docs, threshold=0.8):
    result = []
    for i in range(len(docs)):
        for j in range(len(docs)):
            a = docs[i]["text"].split(" ")
            b = docs[j]["text"].split(" ")
            same = [w for w in a if w in b]
            if len(same) / len(a) > threshold:
                result.append((docs[i]["id"], docs[j]["id"]))
    return result
