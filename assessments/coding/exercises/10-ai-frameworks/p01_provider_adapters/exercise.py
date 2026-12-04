"""Provider adapters behind one interface (task 10.p01)

The problem is described in assessments/coding/10-ai-frameworks.md
"""
from dataclasses import dataclass, field


@dataclass
class Result:
    text: str
    tool_calls: list = field(default_factory=list)
    stop: str = "end"
    input_tokens: int = 0
    output_tokens: int = 0


def to_openai(request):
    raise NotImplementedError


def to_anthropic(request):
    raise NotImplementedError


def from_openai(response):
    raise NotImplementedError


def from_anthropic(response):
    raise NotImplementedError


if __name__ == "__main__":
    request = {"model": "demo", "system": "Answer briefly", "messages": [{"role": "user", "content": "Weather in Kandy?"}],
               "max_tokens": 100, "tools": [{"name": "weather", "description": "Current weather", "schema": {"type": "object"}}]}
    print("openai keys:   ", sorted(to_openai(request)), len(to_openai(request)["messages"]), "messages")
    print("anthropic keys:", sorted(to_anthropic(request)), len(to_anthropic(request)["messages"]), "messages")
    response = {"stop_reason": "end_turn", "content": [{"type": "text", "text": "Sunny, 27 C"}], "usage": {"input_tokens": 21, "output_tokens": 6}}
    print(from_anthropic(response))
