"""Capacity planner for inference (task 14.p03)

The problem is described in assessments/coding/14-mlops-production.md
"""
import math


def replicas(rate, duration, slots, target=0.7, spare=1):
    raise NotImplementedError


def simulate(arrivals, duration, servers, max_queue):
    raise NotImplementedError


if __name__ == "__main__":
    print("replicas needed:", replicas(rate=12, duration=6, slots=16))
    arrivals = [i * 0.1 for i in range(600)]
    for name, servers, queue in [("enough capacity", 22, 1000), ("overload, endless queue", 14, 1000), ("overload, short queue", 14, 10)]:
        print(f"{name:24}", simulate(arrivals, duration=2, servers=servers, max_queue=queue))
