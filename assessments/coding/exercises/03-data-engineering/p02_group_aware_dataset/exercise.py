"""Group-aware dataset split (task 03.p02)

The problem is described in assessments/coding/03-data-engineering.md
"""
import random


def group_split(groups, test_size=0.2, val_size=0.1, seed=0):
    raise NotImplementedError


if __name__ == "__main__":
    patients = ["p1", "p1", "p2", "p3", "p3", "p3", "p4", "p5", "p5", "p6"]
    split = group_split(patients, test_size=0.33, val_size=0.17, seed=7)
    for name, rows in split.items():
        print(f"{name:5} rows={rows} patients={sorted({patients[i] for i in rows})}")
