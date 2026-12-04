"""Reversible redaction of personal data (task 16.p01)

The problem is described in assessments/coding/16-ai-security-governance.md
"""
import re


def redact(text):
    raise NotImplementedError


def restore(text, mapping):
    raise NotImplementedError


if __name__ == "__main__":
    message = "I am Sam, sam@shop.example, +44 20 7946 0958. Refund to GB33 BUKB 2020 1555 5555 55 please."
    safe, mapping = redact(message)
    print(safe)
    model_answer = "We will refund [IBAN_1] and confirm by mail to [EMAIL_1]."
    print(restore(model_answer, mapping))
