"""Project score from a rubric (task 20.p03)

The problem is described in assessments/coding/20-portfolio-capstone.md
"""
def grade(rubric, scores):
    raise NotImplementedError


if __name__ == "__main__":
    rubric = [
        {"name": "works as specified", "weight": 30, "minimum": 3}, {"name": "evaluation", "weight": 25, "minimum": 2},
        {"name": "security", "weight": 20, "minimum": 2}, {"name": "operations", "weight": 15, "minimum": 1},
        {"name": "documentation", "weight": 10, "minimum": 1},
    ]
    print(grade(rubric, {"works as specified": 4, "evaluation": 3, "security": 3, "operations": 2, "documentation": 3}))
    print(grade(rubric, {"works as specified": 4, "evaluation": 4, "security": 1, "operations": 4, "documentation": 4}))
