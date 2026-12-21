# expr_tasks.py
import math


def in_range(x, lo, hi):
    return lo <= x < hi

def ring_prev(idx, n):
    return (idx - 1) % n

def first_or_default(items, default):
    return next(iter(items), default)

def safe_div(a, b):
    return a / b if b != 0 else 0

print(first_or_default("abc", ""))
print(math.copysign(1, -0.0))
