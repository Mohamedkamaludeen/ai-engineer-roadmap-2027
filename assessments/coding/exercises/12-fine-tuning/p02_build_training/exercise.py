"""Build training examples with correct masking (task 12.p02)

The problem is described in assessments/coding/12-fine-tuning.md
"""
IGNORE = -100


def build_example(messages, encode, max_len):
    raise NotImplementedError


if __name__ == "__main__":
    vocabulary = {}
    def encode(text):
        import re
        return [vocabulary.setdefault(t, len(vocabulary)) for t in re.findall(r"<\|\w+\|>|\w+|\S|\n", text)]

    chat = [{"role": "user", "content": "Classify: late delivery"}, {"role": "assistant", "content": "shipping"}]
    example = build_example(chat, encode, 64)
    names = {v: k for k, v in vocabulary.items()}
    for token, label in zip(example["input_ids"], example["labels"]):
        print(f"{names[token]!r:16} {'learn' if label != IGNORE else '-'}")
