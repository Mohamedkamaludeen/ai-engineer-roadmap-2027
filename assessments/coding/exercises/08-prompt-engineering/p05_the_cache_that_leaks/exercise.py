"""The cache that leaks and never hits (task 08.p05)

The problem is described in assessments/coding/08-prompt-engineering.md
"""
import time


class ResponseCache:
    def __init__(self, ttl=60):
        self.store, self.ttl = {}, ttl

    def key(self, request):
        return f"{request['prompt']}-{time.time():.0f}"

    def get(self, request):
        value = self.store.get(request["prompt"]) or self.store.get(self.key(request))
        return value

    def put(self, request, answer):
        self.store[self.key(request)] = answer
        self.store[request["prompt"]] = answer


if __name__ == "__main__":
    cache = ResponseCache()
    cache.put({"prompt": "My balance?", "tenant": "a", "model": "m1"}, "A has 100")
    print(cache.get({"prompt": "My balance?", "tenant": "b", "model": "m1"}))
