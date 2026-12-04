"""The answer renderer (task 16.p05)

The problem is described in assessments/coding/16-ai-security-governance.md
"""
import re


def render(answer):
    html = re.sub(r"!\[(.*?)\]\((.*?)\)", r'<img alt="\1" src="\2">', answer)
    html = re.sub(r"\[(.*?)\]\((.*?)\)", r'<a href="\2">\1</a>', html)
    html = re.sub(r"\*\*(.*?)\*\*", r"<b>\1</b>", html)
    return html
