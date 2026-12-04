"""Sticky assignment and canary share (task 14.p04)

The problem is described in assessments/coding/14-mlops-production.md
"""
import hashlib


def bucket(user, salt):
    return int(hashlib.sha256(f"{salt}:{user}".encode()).hexdigest(), 16) % 100


def group(user, salt, share):
    return "new" if bucket(user, salt) < share else "old"


users = [f"user{i}" for i in range(10_000)]
at10 = {u for u in users if group(u, "ranker-v2", 10) == "new"}
at30 = {u for u in users if group(u, "ranker-v2", 30) == "new"}
print("close to 10%:", 900 < len(at10) < 1100)
print("early users stay in the new group:", at10 <= at30)

other = {u for u in users if group(u, "ranker-v3", 10) == "new"}
overlap = len(at10 & other) / len(at10)
print("same users hit by the next experiment, about 10%:", 0.06 < overlap < 0.14)
same_salt = {u for u in users if group(u, "ranker-v2", 10) == "new"}
print("without a new salt, the same users are always first:", same_salt == at10)
