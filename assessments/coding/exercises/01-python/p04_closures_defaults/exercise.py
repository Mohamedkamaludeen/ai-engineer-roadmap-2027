"""Closures, defaults and identity (task 01.p04)

The problem is described in assessments/coding/01-python.md
"""
def log(message, history=[]):
    history.append(message)
    return len(history)


print(log("a"), log("b"), log("c", []))

functions = [lambda x: x * n for n in (1, 2, 3)]
print([f(10) for f in functions])

grid = [[0] * 2] * 2
grid[0][1] = 7
print(grid)

first = (1, [2, 3])
second = (1, [2, 3])
print(first == second, first is second, first[1] is second[1])

numbers = iter([1, 2, 3, 4])
print(list(zip(numbers, numbers)))
