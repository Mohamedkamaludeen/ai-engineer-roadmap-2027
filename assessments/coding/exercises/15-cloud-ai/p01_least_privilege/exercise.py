"""Least-privilege policy evaluator (task 15.p01)

The problem is described in assessments/coding/15-cloud-ai.md
"""
def is_allowed(policies, action, resource):
    raise NotImplementedError


def findings(policies):
    raise NotImplementedError


if __name__ == "__main__":
    policies = {
        "rag-api": [
            {"effect": "Allow", "actions": ["bedrock:InvokeModel"], "resources": ["foundation-model/embed-*", "foundation-model/chat-small"]},
            {"effect": "Allow", "actions": ["s3:*"], "resources": ["*"]},
        ]
    }
    for action, resource in [("bedrock:InvokeModel", "foundation-model/chat-small"), ("bedrock:InvokeModel", "foundation-model/chat-large"), ("s3:DeleteBucket", "customer-data")]:
        print(f"{action:22} {resource:30} {'allowed' if is_allowed(policies, action, resource) else 'denied'}")
    print(findings(policies))
