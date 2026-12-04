"""LRU cache with expiry (task 19.p01)

The problem is described in assessments/coding/19-interview-preparation.md
"""
class LRUCache:
    def __init__(self, capacity, ttl, clock):
        raise NotImplementedError

    def get(self, key):
        raise NotImplementedError

    def put(self, key, value):
        raise NotImplementedError

    def __len__(self):
        raise NotImplementedError


if __name__ == "__main__":
    time_now = [0]
    cache = LRUCache(2, ttl=60, clock=lambda: time_now[0])
    cache.put("q1", "answer 1")
    cache.put("q2", "answer 2")
    cache.get("q1")
    cache.put("q3", "answer 3")
    print([cache.get(k) for k in ("q1", "q2", "q3")])
    time_now[0] = 61
    print(cache.get("q1"), len(cache))
