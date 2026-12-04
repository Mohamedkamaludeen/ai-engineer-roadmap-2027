"""Context window manager (task 07.p03)

The problem is described in assessments/coding/07-generative-ai-llms.md
"""
def fit_messages(messages, budget, count):
    raise NotImplementedError


if __name__ == "__main__":
    words = lambda text: len(text.split())
    chat = [
        {"role": "system", "content": "You are a concise travel assistant"},
        {"role": "user", "content": "Find flights from Colombo to Riyadh next week please"},
        {"role": "assistant", "content": "searching flights"},
        {"role": "tool", "content": "UL265 06:30 direct 4h50 price 310"},
        {"role": "assistant", "content": "The best option is UL265 at 06:30"},
        {"role": "user", "content": "Is baggage included"},
    ]
    for budget in (12, 20, 30, 60):
        print(budget, [m["role"] for m in fit_messages(chat, budget, words)])
