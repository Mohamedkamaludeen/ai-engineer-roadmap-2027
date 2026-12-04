"""Cloud cost estimator with break-even (task 15.p02)

The problem is described in assessments/coding/15-cloud-ai.md
"""
import math


def token_cost(requests, input_tokens, output_tokens, price_in, price_out):
    raise NotImplementedError


def provisioned_cost(units, hourly_price, hours=730):
    raise NotImplementedError


def units_needed(hourly_requests, tokens_per_request, unit_tokens_per_minute):
    raise NotImplementedError


def recommend(hourly_requests, input_tokens, output_tokens, price_in, price_out, unit_tokens_per_minute, hourly_price):
    raise NotImplementedError


if __name__ == "__main__":
    office = [0] * 8 + [600, 1200, 1500, 1400, 900, 1300, 1400, 1100, 700] + [100] * 7
    always = [sum(office) / 24] * 24
    for name, profile in [("office hours", office), ("evenly spread", always)]:
        print(f"{name:14}", recommend(profile, 3000, 300, 2.0, 8.0, 60_000, 3.0))
