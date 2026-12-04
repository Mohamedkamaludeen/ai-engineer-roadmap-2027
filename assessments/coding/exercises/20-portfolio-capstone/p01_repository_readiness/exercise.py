"""Repository readiness checker (task 20.p01)

The problem is described in assessments/coding/20-portfolio-capstone.md
"""
import re


def check_repo(files):
    raise NotImplementedError


if __name__ == "__main__":
    repository = {
        "README.md": "# Policy assistant\n## Quick start\nmake run\n## Results\n86% correct on 150 questions",
        "requirements.txt": "fastapi", "tests/unit/test_chunks.py": "", "settings.py": 'password = "SuperSecretValue123"',
    }
    report = check_repo(repository)
    print("score:", report["score"])
    for issue in report["issues"]:
        print("-", issue)
