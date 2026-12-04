"""Quick-fire theory numbers (task 19.p04)

The problem is described in assessments/coding/19-interview-preparation.md
"""
import math

print("1. parameters of Linear(768, 3072) with bias:", 768 * 3072 + 3072)
print("2. initial loss for 50,000 classes:", round(math.log(50_000), 2))
print("3. F1 for precision 0.5 and recall 1.0:", round(2 * 0.5 * 1 / 1.5, 3))
print("4. raw vectors, 10M x 768 float32 in GB:", round(10e6 * 768 * 4 / 1e9, 1))
print("5. P(at least one error) for 20 steps at 1%:", round(1 - 0.99**20, 3))
print("6. standard error of an accuracy of 0.9 with n=400:", round(math.sqrt(0.9 * 0.1 / 400), 4))
print("7. LoRA parameters, r=8, 4096x4096:", 8 * (4096 + 4096))
print("8. attention scores for 2,000 tokens, 12 heads, 12 layers:", f"{2000**2 * 12 * 12:,}")
