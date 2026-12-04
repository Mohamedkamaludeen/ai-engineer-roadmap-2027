"""Tool schema from type hints (task 10.p03)

The problem is described in assessments/coding/10-ai-frameworks.md
"""
def tool_schema(func):
    raise NotImplementedError


def call_tool(func, args):
    raise NotImplementedError


if __name__ == "__main__":
    def convert(amount: float, currency: str, round_up: bool = False) -> float:
        """Convert an amount to euros."""
        return amount * {"USD": 0.5, "EUR": 1.0}[currency]

    schema = tool_schema(convert)
    print(schema["name"], "-", schema["description"])
    print({k: v.get("type") for k, v in schema["schema"]["properties"].items()}, "required:", schema["schema"]["required"])
    print(call_tool(convert, {"amount": 10, "currency": "USD"}))
    print("rejected:", "error" in call_tool(convert, {"amount": "ten", "currency": "USD"}))
