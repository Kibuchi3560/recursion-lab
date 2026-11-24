"""
LEVEL 4 - FIND THE BUG
Every function below is broken. For each one:
  1. Run this file and read the failure.
  2. Write a one-line comment above the function saying WHY it's broken.
  3. Fix it.
Run:  python level_4_debug.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from check import run


# Bug: no base case, so the calls never stop.
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)


# Bug: n + 1 moves AWAY from the base case.
def countdown(n):
    """countdown(3) -> [3, 2, 1]"""
    if n == 0:
        return []
    return [n] + countdown(n - 1)


# Bug: the result of n + sum_to(n - 1) was computed but never returned.
def sum_to(n):
    """sum_to(3) -> 6  (3 + 2 + 1 + 0)"""
    if n == 0:
        return 0
    return n + sum_to(n - 1)


# Bug: base case only covers length 1, so [] recurses into nums[0] and crashes.
def sum_list(nums):
    """sum_list([1, 2, 3]) -> 6"""
    if not nums:
        return 0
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
