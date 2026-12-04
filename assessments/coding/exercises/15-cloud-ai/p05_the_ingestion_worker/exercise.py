"""The ingestion worker that loses files (task 15.p05)

The problem is described in assessments/coding/15-cloud-ai.md
"""
class Worker:
    def __init__(self, index):
        self.index = index
        self.seen = []

    def handle(self, events):
        for event in events:
            try:
                if event["key"] in self.seen:
                    continue
                self.seen.append(event["key"])
                self.index[event["key"]] = event["body"].lower()
            except Exception:
                pass
        return "ok"
