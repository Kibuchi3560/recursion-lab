"""
LEVEL 0 - TRACE BY HAND
Do NOT run the functions to find the answers. Trace on paper first, write
your answer below, THEN run this file to check yourself.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from check import run


def countdown(n):
    if n == 0:
        print("Go!")
        return
    print(n)
    countdown(n - 1)


def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)


def mystery(n):
    if n == 0:
        return 0
    return n + mystery(n - 1)


def show(n):
    if n == 0:
        return
    show(n - 1)
    print(n)


# 1.1  What does countdown(3) print, in order? Example format: [3, 2, 1, 'Go!']
answer_1_1 = [3, 2, 1, 'Go!']

# 1.2  What does factorial(4) return?
answer_1_2 = 24

# 1.3  What does mystery(4) return?
answer_1_3 = 10

# 1.4  What does show(3) print, in order? (the print is AFTER the recursive call)
answer_1_4 = [1, 2, 3]


if __name__ == "__main__":
    run("Level 0 - Trace by hand", [
        ("1.1 countdown(3) output", lambda: answer_1_1, (), [3, 2, 1, "Go!"]),
        ("1.2 factorial(4)", lambda: answer_1_2, (), 24),
        ("1.3 mystery(4)", lambda: answer_1_3, (), 10),
        ("1.4 show(3) output", lambda: answer_1_4, (), [1, 2, 3]),
    ])
