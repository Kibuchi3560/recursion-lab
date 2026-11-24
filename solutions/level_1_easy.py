"""
LEVEL 1 - EASY
Write each function RECURSIVELY (no loops, no built-in shortcuts like sum()).
For each one, first say: base case? smaller input? trust the recursive call?
Run:  python level_1_easy.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from check import run


def factorial(n):
    """factorial(5) -> 120"""
    if n == 0:
        return 1
    return n * factorial(n - 1)


def sum_list(nums):
    """sum_list([1, 2, 3, 4]) -> 10"""
    if not nums:
        return 0
    return nums[0] + sum_list(nums[1:])


def power(base, exp):
    """power(2, 5) -> 32   (exp is a non-negative int)"""
    if exp == 0:
        return 1
    return base * power(base, exp - 1)


def reverse_string(s):
    """reverse_string('hello') -> 'olleh'"""
    if s == "":
        return ""
    return reverse_string(s[1:]) + s[0]


if __name__ == "__main__":
    run("Level 1 - Easy", [
        ("factorial(0)", factorial, (0,), 1),
        ("factorial(1)", factorial, (1,), 1),
        ("factorial(5)", factorial, (5,), 120),
        ("factorial(10)", factorial, (10,), 3628800),
        ("sum_list([])", sum_list, ([],), 0),
        ("sum_list([7])", sum_list, ([7],), 7),
        ("sum_list([1,2,3,4])", sum_list, ([1, 2, 3, 4],), 10),
        ("sum_list([-1,1,-1,1])", sum_list, ([-1, 1, -1, 1],), 0),
        ("power(2, 0)", power, (2, 0), 1),
        ("power(2, 5)", power, (2, 5), 32),
        ("power(5, 3)", power, (5, 3), 125),
        ("power(0, 4)", power, (0, 4), 0),
        ("reverse_string('')", reverse_string, ("",), ""),
        ("reverse_string('a')", reverse_string, ("a",), "a"),
        ("reverse_string('hello')", reverse_string, ("hello",), "olleh"),
        ("reverse_string('racecar')", reverse_string, ("racecar",), "racecar"),
    ])
