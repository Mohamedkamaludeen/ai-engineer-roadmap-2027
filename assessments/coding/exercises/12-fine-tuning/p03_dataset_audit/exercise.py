"""Dataset audit and leakage-free split (task 12.p03)

The problem is described in assessments/coding/12-fine-tuning.md
"""
def audit(train, test, near=0.8):
    raise NotImplementedError


if __name__ == "__main__":
    train = [{"prompt": "Translate the product name for the German shop page", "answer": "A"},
             {"prompt": "translate the product name for the german shop page", "answer": "B"},
             {"prompt": "Summarise this ticket", "answer": ""}]
    test = [{"prompt": "Translate the product name for the German shop page now", "answer": "A"},
            {"prompt": "Write a refund email", "answer": "C"}]
    for name, value in audit(train, test).items():
        print(f"{name:12} {value}")
