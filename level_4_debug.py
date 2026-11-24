"""
LEVEL 4 - FIND THE BUG
Every function below is broken. For each one:
  1. Run this file and read the failure.
  2. Write a one-line comment above the function saying WHY it's broken.
  3. Fix it.
Run:  python level_4_debug.py
"""
from check import run


def factorial(n):
    return n * factorial(n - 1)


def countdown(n):
    """countdown(3) -> [3, 2, 1]"""
    if n == 0:
        return []
    return [n] + countdown(n + 1)


def sum_to(n):
    """sum_to(3) -> 6  (3 + 2 + 1 + 0)"""
    if n == 0:
        return 0
    n + sum_to(n - 1)


def sum_list(nums):
    """sum_list([1, 2, 3]) -> 6"""
    if len(nums) == 1:
        return nums[0]
    return nums[0] + sum_list(nums[1:])


if __name__ == "__main__":
    run("Level 4 - Debug", [
        ("factorial(0)", factorial, (0,), 1),
        ("factorial(5)", factorial, (5,), 120),
        ("countdown(0)", countdown, (0,), []),
        ("countdown(3)", countdown, (3,), [3, 2, 1]),
        ("sum_to(0)", sum_to, (0,), 0),
        ("sum_to(3)", sum_to, (3,), 6),
        ("sum_to(100)", sum_to, (100,), 5050),
        ("sum_list([])", sum_list, ([],), 0),
        ("sum_list([5])", sum_list, ([5],), 5),
        ("sum_list([1,2,3])", sum_list, ([1, 2, 3],), 6),
    ])
