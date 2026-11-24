"""
LEVEL 3 - CHALLENGE
Run:  python level_3_challenge.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from functools import cache
from itertools import combinations

from check import run


def flatten(lst):
    """flatten([1, [2, [3, 4]], 5]) -> [1, 2, 3, 4, 5]
    Hint: if an item is a list, flatten it recursively."""
    result = []
    for item in lst:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result


def subsets(nums):
    """subsets([1, 2, 3]) -> all 8 subsets (any order), as lists.
    Hint: take the first item; get the subsets of the rest; each of those
    either includes the first item or doesn't."""
    if not nums:
        return [[]]
    rest = subsets(nums[1:])
    return rest + [[nums[0]] + s for s in rest]


@cache
def ways(n):
    """Number of ways to climb n stairs taking 1 or 2 steps at a time.
    ways(5) -> 8. Needs memoization for big n."""
    if n <= 1:
        return 1
    return ways(n - 1) + ways(n - 2)


def hanoi_moves(n):
    """Minimum moves for Tower of Hanoi with n disks. hanoi_moves(3) -> 7
    Hint: move n-1 away, move the big one, move n-1 back on top."""
    if n == 0:
        return 0
    return 2 * hanoi_moves(n - 1) + 1


def _norm(result):
    """Order-independent form so subsets can come back in any order."""
    return sorted(tuple(sorted(s)) for s in result)


def _expected_subsets(nums):
    return sorted(c for r in range(len(nums) + 1) for c in combinations(sorted(nums), r))


if __name__ == "__main__":
    run("Level 3 - Challenge", [
        ("flatten([])", flatten, ([],), []),
        ("flatten([1,2,3])", flatten, ([1, 2, 3],), [1, 2, 3]),
        ("flatten([1,[2,[3,4]],5])", flatten, ([1, [2, [3, 4]], 5],), [1, 2, 3, 4, 5]),
        ("flatten([[1],[2],[3]])", flatten, ([[1], [2], [3]],), [1, 2, 3]),
        ("flatten([[[]]])", flatten, ([[[]]],), []),
        ("flatten deeply nested", flatten, ([1, [2, [3, [4, [5]]]]],), [1, 2, 3, 4, 5]),
        ("subsets([])", lambda x: _norm(subsets(x)), ([],), [()]),
        ("subsets([1])", lambda x: _norm(subsets(x)), ([1],), _expected_subsets([1])),
        ("subsets([1,2,3])", lambda x: _norm(subsets(x)), ([1, 2, 3],), _expected_subsets([1, 2, 3])),
        ("subsets([1,2,3,4]) has 16", lambda x: len(subsets(x)), ([1, 2, 3, 4],), 16),
        ("ways(0)", ways, (0,), 1),
        ("ways(1)", ways, (1,), 1),
        ("ways(5)", ways, (5,), 8),
        ("ways(10)", ways, (10,), 89),
        ("ways(50)  <- needs memoization", ways, (50,), 20365011074),
        ("hanoi_moves(0)", hanoi_moves, (0,), 0),
        ("hanoi_moves(1)", hanoi_moves, (1,), 1),
        ("hanoi_moves(3)", hanoi_moves, (3,), 7),
        ("hanoi_moves(10)", hanoi_moves, (10,), 1023),
    ])
