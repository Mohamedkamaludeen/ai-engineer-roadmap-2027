from exercise import check_repo

GOOD = {
    "README.md": "# App\n## Quick start\nrun\n## Results \n90%\n## limitations\nsmall set",
    "tests/test_app.py": "", ".github/workflows/ci.yml": "", "LICENSE": "", "pyproject.toml": "", "evaluation/cases.jsonl": "",
}


def test_complete_repository():
    assert check_repo(GOOD) == {"score": 100, "issues": []}


def test_empty_repository():
    r = check_repo({})
    assert r["score"] == 10
    assert r["issues"] == ["missing README.md", "no tests", "no CI workflow", "no license", "no dependency file", "no evaluation"]


def test_heading_must_be_a_full_line():
    r = check_repo({**GOOD, "README.md": "## Quick start\nSee ## Results below\n## Limitations"})
    assert r["issues"] == ["README lacks ## Results"] and r["score"] == 90


def test_secrets():
    r = check_repo({**GOOD, "app/config.py": 'API_KEY = "abcd1234abcd1234abcd"', "b.env": "token: 'zzzzzzzzzzzzzzzzzzzz'"})
    assert r["issues"] == ["possible secret in app/config.py", "possible secret in b.env"] and r["score"] == 90


def test_placeholders_are_allowed():
    assert check_repo({**GOOD, "config.example.py": 'API_KEY = "your-key"'})["score"] == 100
