"""Money and rounding (task 20.p04)

The problem is described in assessments/coding/20-portfolio-capstone.md
"""
from decimal import ROUND_HALF_UP, Decimal

print(sum([0.1] * 3) == 0.3, sum([Decimal("0.1")] * 3) == Decimal("0.3"))
print(round(2.675, 2), round(Decimal("2.675"), 2))
print(Decimal(0.1) == Decimal("0.1"))
amounts = [Decimal("10.005"), Decimal("10.005")]
cent = Decimal("0.01")
per_line = sum(a.quantize(cent, ROUND_HALF_UP) for a in amounts)
at_end = sum(amounts).quantize(cent, ROUND_HALF_UP)
print(per_line, at_end)
print(round(0.5), round(1.5), round(2.5))
