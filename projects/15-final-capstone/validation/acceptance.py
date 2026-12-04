"""Collect the acceptance results of your capstone in one report. Standard library only.

Usage:  python validation/acceptance.py evidence.json
Copy validation/evidence.example.json to your project and replace the values with your own measurements.
The script checks that each criterion has evidence and that the measured values meet the limits.
"""
import json
import sys
from pathlib import Path

NUMBERS = {
    "evaluation.questions": (">=", 100), "evaluation.correctness": (">=", 0.80), "evaluation.abstention_accuracy": (">=", 0.80), "evaluation.citation_precision": (">=", 0.95),
    "evaluation.retrieval_recall_at_5": (">=", 0.90), "security.attack_cases": (">=", 30), "security.permission_violations": ("<=", 0), "security.tool_actions_without_approval": ("<=", 0),
    "performance.tested_rps": (">=", 5), "performance.p95_seconds": ("<=", 10), "performance.error_rate": ("<=", 0.01), "cost.per_successful_answer": ("<=", 0.10),
    "operations.days_in_use": (">=", 28), "operations.real_users": (">=", 5), "operations.rollback_minutes": ("<=", 15), "operations.restore_hours": ("<=", 4),
    "quality.test_coverage_core": (">=", 0.75), "quality.decision_records": (">=", 5),
}
EVIDENCE = [
    "architecture_document", "architecture_diagram", "threat_model", "evaluation_report", "failure_analysis", "ci_pipeline", "infrastructure_code", "dashboard", "alert_test",
    "incident_or_drill", "api_documentation", "user_guide", "privacy_and_retention", "demo_recording", "final_report",
]


def lookup(data, path):
    for part in path.split("."):
        data = data.get(part) if isinstance(data, dict) else None
    return data


def main(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    open_items = 0
    print("Measured criteria")
    for name, (operator, limit) in NUMBERS.items():
        value = lookup(data, name)
        ok = isinstance(value, (int, float)) and (value >= limit if operator == ">=" else value <= limit)
        open_items += not ok
        print(f"  {'ok  ' if ok else 'OPEN'} {name:38} {'-' if value is None else value}  ({operator} {limit})")
    print("\nEvidence")
    for name in EVIDENCE:
        link = (data.get("evidence") or {}).get(name)
        ok = isinstance(link, str) and bool(link.strip()) and "replace" not in link.lower()
        open_items += not ok
        print(f"  {'ok  ' if ok else 'OPEN'} {name:38} {link or '-'}")
    print("\nACCEPTED: all criteria are met" if not open_items else f"\n{open_items} item(s) open")
    return bool(open_items)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    raise SystemExit(main(sys.argv[1]))
