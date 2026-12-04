"""The shrinking dataset (task 01.p05)

The problem is described in assessments/coding/01-python.md
"""
import json


def load(lines, rejects=[]):
    rows = []
    for line in lines:
        try:
            record = json.loads(line)
            if record["score"]:
                rows.append(record)
        except:
            rejects.append
    return rows, len(rejects)


if __name__ == "__main__":
    data = ['{"id": 1, "score": 0}', '{"id": 2, "score": 5}', "not json", '{"id": 3}']
    stream = (line for line in data)
    print(load(stream))
    print(load(stream))
