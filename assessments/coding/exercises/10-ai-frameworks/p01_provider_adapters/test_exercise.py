import pytest
from exercise import from_anthropic, from_openai, to_anthropic, to_openai

TOOL = {"name": "weather", "description": "Get weather", "schema": {"type": "object"}}
REQUEST = {"model": "m", "system": "Be brief", "messages": [{"role": "user", "content": "hi"}],
           "max_tokens": 50, "tools": [TOOL]}


def test_system_prompt_position():
    assert to_openai(REQUEST)["messages"][0] == {"role": "system", "content": "Be brief"}
    anthropic = to_anthropic(REQUEST)
    assert anthropic["system"] == "Be brief" and len(anthropic["messages"]) == 1


def test_tool_formats():
    assert to_openai(REQUEST)["tools"][0]["function"]["parameters"] == {"type": "object"}
    assert to_anthropic(REQUEST)["tools"][0]["input_schema"] == {"type": "object"}


def test_empty_fields_are_left_out():
    minimal = {**REQUEST, "system": None, "tools": []}
    for payload in (to_openai(minimal), to_anthropic(minimal)):
        assert "tools" not in payload and "system" not in payload
    assert REQUEST["messages"] == [{"role": "user", "content": "hi"}]


OPENAI = {"choices": [{"finish_reason": "tool_calls", "message": {"content": None, "tool_calls": [
    {"id": "1", "function": {"name": "weather", "arguments": '{"city": "Galle"}'}}]}}],
    "usage": {"prompt_tokens": 9, "completion_tokens": 4}}
ANTHROPIC = {"stop_reason": "tool_use", "content": [
    {"type": "tool_use", "id": "1", "name": "weather", "input": {"city": "Galle"}}],
    "usage": {"input_tokens": 9, "output_tokens": 4}}


def test_responses_normalise_to_the_same_result():
    assert from_openai(OPENAI) == from_anthropic(ANTHROPIC)
    assert from_openai(OPENAI).tool_calls == [{"id": "1", "name": "weather", "args": {"city": "Galle"}}]


@pytest.mark.parametrize("reason,expected", [("end_turn", "end"), ("max_tokens", "length")])
def test_stop_reasons(reason, expected):
    response = {**ANTHROPIC, "stop_reason": reason, "content": [{"type": "text", "text": "a"}, {"type": "text", "text": "b"}]}
    result = from_anthropic(response)
    assert result.stop == expected and result.text == "ab"
