"""Views, copies and broadcasting (task 03.p04)

The problem is described in assessments/coding/03-data-engineering.md
"""
import numpy as np

a = np.arange(6).reshape(2, 3)
row = a[0]
row += 10
print(a.tolist())

mask = a[a > 10]
mask[:] = 0
print(a.sum())

pred = np.array([[1.0], [2.0], [3.0]])
target = np.array([1.0, 2.0, 3.0])
diff = pred - target
print(diff.shape, round(float((diff**2).mean()), 3))
print(float(((pred[:, 0] - target) ** 2).mean()))

print((a - a.mean(axis=0)).tolist())
