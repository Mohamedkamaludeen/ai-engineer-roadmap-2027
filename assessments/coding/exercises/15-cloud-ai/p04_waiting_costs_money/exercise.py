"""Waiting costs money (task 15.p04)

The problem is described in assessments/coding/15-cloud-ai.md
"""
import math

requests = 5_000_000
duration = 20.0

function_gb, price_gb_second = 0.5, 0.0000166667
functions = requests * duration * function_gb * price_gb_second

concurrency = 80
peak_per_second = 6
containers = max(2, math.ceil(peak_per_second * duration / concurrency))
vcpu_hour, gb_hour = 0.04, 0.0045
always_on = containers * 730 * (1 * vcpu_hour + 2 * gb_hour)

print("function GB-seconds:", f"{requests * duration * function_gb:,.0f}")
print("functions:", round(functions, 2))
print("containers:", containers, "cost:", round(always_on, 2))
print("per 1,000 requests:", round(functions / 5000, 4), "vs", round(always_on / 5000, 4))
print("break-even requests:", round(always_on / (duration * function_gb * price_gb_second)))
