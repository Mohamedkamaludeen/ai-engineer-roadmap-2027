from typing import Literal

import pytest
from exercise import call_tool, tool_schema


def book(city: str, nights: int = 1, board: Literal["none", "breakfast"] = "none") -> str:
    """Book a hotel room.

    More details that the model does not need.
    """
    return f"{city}/{nights}/{board}"


def test_schema():
    s = tool_schema(book)
    assert s["name"] == "book" and s["description"] == "Book a hotel room."
    assert s["schema"]["required"] == ["city"]
    assert s["schema"]["properties"]["board"]["enum"] == ["none", "breakfast"]
    assert s["schema"]["additionalProperties"] is False


def test_valid_call_with_defaults():
    assert call_tool(book, {"city": "Kandy"}) == {"result": "Kandy/1/none"}


def test_invalid_calls_name_the_field():
    assert call_tool(book, {})["error"].startswith("city:")
    assert "board" in call_tool(book, {"city": "x", "board": "dinner"})["error"]
    assert "admin" in call_tool(book, {"city": "x", "admin": True})["error"]


def test_missing_annotation():
    with pytest.raises(TypeError):
        tool_schema(lambda x: x)
