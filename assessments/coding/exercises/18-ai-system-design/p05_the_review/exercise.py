"""The review that missed the leak (task 18.p05)

The problem is described in assessments/coding/18-ai-system-design.md
"""
def build_request(body, session):
    tenant = body.get("tenant_id") or session["tenant"]
    return {
        "cache_key": body["question"].strip().lower(),
        "filter": {"tenant": tenant, "groups": session.get("groups_at_login", ["*"])},
        "model": body.get("model", "default"),
    }
