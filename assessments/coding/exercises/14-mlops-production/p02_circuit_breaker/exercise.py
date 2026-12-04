"""Circuit breaker for a slow or failing model (task 14.p02)

The problem is described in assessments/coding/14-mlops-production.md
"""
class Open(Exception):
    pass


class Breaker:
    def __init__(self, threshold, window, cooldown, slow, clock):
        raise NotImplementedError

    @property
    def state(self):
        raise NotImplementedError

    def call(self, func):
        raise NotImplementedError


if __name__ == "__main__":
    time_now = [0.0]
    breaker = Breaker(threshold=3, window=4, cooldown=30, slow=5, clock=lambda: time_now[0])
    durations = [1.2, 1.4, 12.0, 14.5, 13.0]
    for d in durations:
        print(f"{d:>5}s ->", breaker.call(lambda: ("answer", d)), breaker.state)
    try:
        breaker.call(lambda: ("answer", 1.0))
    except Open as exc:
        print("blocked:", exc, "-> use the fallback")
    time_now[0] = 31
    print("after cooldown:", breaker.state, "->", breaker.call(lambda: ("answer", 1.1)), breaker.state)
