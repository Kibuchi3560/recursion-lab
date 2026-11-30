"""
LEVEL 2 - MEDIUM
Still recursive only. Hints:
  n // 10 removes the last digit of n, n % 10 is the last digit.
Run:  python level_2_medium.py
"""
from check import run


def count_digits(n):
    """count_digits(4829) -> 4   (n >= 0)"""

    n_string =str(n)
    if not n_string:
        return 0
    return(len(n_string[:1]) + count_digits(n_string[1:]) )
    pass


def sum_digits(n):
    """sum_digits(4829) -> 23   (n >= 0)"""
    n_string = str(n)
    if n_string == '':
        return 0
    return (int(n_string[:1])+ sum_digits(n_string[1:]))
    pass


def is_palindrome(s):
    """is_palindrome('racecar') -> True, is_palindrome('abca') -> False""" 
    if len(s) <= 1:
        return True
    if not s[0] == s[-1]:
        return False
    return(is_palindrome(s[1:-1]))
        


def fib(n):
    """fib(0)=0, fib(1)=1, fib(n)=fib(n-1)+fib(n-2)
    Step 1: write the plain recursive version.
    Step 2: the 'memoized' tests at the bottom will be painfully slow until you
            add memoization (functools.cache or a dict)."""
    if not n:
        return 0
    if n >= 1:
        a = 0
        b = 1
        for _ in range(n):
            a,b = b,a+b
    return(a)


if __name__ == "__main__":
    run("Level 2 - Medium", [
        ("count_digits(0)", count_digits, (0,), 1),
        ("count_digits(7)", count_digits, (7,), 1),
        ("count_digits(4829)", count_digits, (4829,), 4),
        ("count_digits(1000000)", count_digits, (1000000,), 7),
        ("sum_digits(0)", sum_digits, (0,), 0),
        ("sum_digits(4829)", sum_digits, (4829,), 23),
        ("sum_digits(1000)", sum_digits, (1000,), 1),
        ("is_palindrome('')", is_palindrome, ("",), True),
        ("is_palindrome('a')", is_palindrome, ("a",), True),
        ("is_palindrome('racecar')", is_palindrome, ("racecar",), True),
        ("is_palindrome('abba')", is_palindrome, ("abba",), True),
        ("is_palindrome('abca')", is_palindrome, ("abca",), False),
        ("fib(0)", fib, (0,), 0),
        ("fib(1)", fib, (1,), 1),
        ("fib(10)", fib, (10,), 55),
        ("fib(20)", fib, (20,), 6765),
        ("fib(30)", fib, (30,), 832040),
        ("fib(50)  <- needs memoization", fib, (50,), 12586269025),
        ("fib(90)  <- needs memoization", fib, (90,), 2880067194370816120),
    ])
