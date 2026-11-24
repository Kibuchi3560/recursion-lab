"""Tiny test runner shared by every level file. You don't need to edit this."""
import sys


def run(level, tests):
    """tests: list of (label, function, args_tuple, expected)."""
    print(f"\n=== {level} ===")
    passed = 0
    for label, func, args, expected in tests:
        try:
            got = func(*args)
            ok = got == expected
        except RecursionError:
            got, ok = "RecursionError (missing or unreachable base case?)", False
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        mark = "PASS" if ok else "FAIL"
        print(f"[{mark}] {label}")
        if not ok:
            print(f"        expected: {expected!r}")
            print(f"        got:      {got!r}")
        passed += ok
    print(f"\n{passed}/{len(tests)} passed")
    if passed != len(tests):
        sys.exit(1)
