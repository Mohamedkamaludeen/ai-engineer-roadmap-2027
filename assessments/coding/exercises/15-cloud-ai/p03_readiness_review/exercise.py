"""Readiness review of an architecture description (task 15.p03)

The problem is described in assessments/coding/15-cloud-ai.md
"""
def review(system):
    raise NotImplementedError


if __name__ == "__main__":
    system = {"components": {
        "chat-api": {"type": "api", "public": True, "auth": True, "replicas": 1, "identity": "managed", "alerts": True},
        "vectors": {"type": "database", "encrypted": True, "alerts": True},
        "documents": {"type": "storage", "encrypted": True, "public": True, "auth": False, "alerts": True},
        "llm": {"type": "model", "identity": "key", "max_tokens": 800, "alerts": True},
    }}
    for severity, component, message in review(system):
        print(f"{severity:7} {component:10} {message}")
