import pytest
from exercise import build_example

encode = lambda text: [ord(c) for c in text]
decode = lambda ids: "".join(chr(i) for i in ids if i != -100)
CHAT = [{"role": "system", "content": "S"}, {"role": "user", "content": "hi"}, {"role": "assistant", "content": "yo"}]


def test_text_and_lengths():
    ex = build_example(CHAT, encode, 1000)
    assert decode(ex["input_ids"]) == "<|system|>\nS<|end|><|user|>\nhi<|end|><|assistant|>\nyo<|end|>"
    assert len(ex["input_ids"]) == len(ex["labels"])


def test_only_the_answer_and_end_marker_are_learned():
    assert decode(build_example(CHAT, encode, 1000)["labels"]) == "yo<|end|>"


def test_multi_turn():
    chat = CHAT + [{"role": "user", "content": "more"}, {"role": "assistant", "content": "ok"}]
    assert decode(build_example(chat, encode, 1000)["labels"]) == "yo<|end|>ok<|end|>"


def test_too_long_is_dropped_not_cut():
    assert build_example(CHAT, encode, 10) is None


def test_invalid_conversations():
    for chat in ([], CHAT[:2]):
        with pytest.raises(ValueError):
            build_example(chat, encode, 100)
