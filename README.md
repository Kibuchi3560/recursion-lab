# Recursion Lab (Python)

Hands-on practice for recursion, split into one file per difficulty level.
Each file has exercises with stubs for you to fill in, plus built-in test cases.

## Structure

| File | What it covers |
|---|---|
| `level_0_trace.py` | Trace code by hand, then check your answers |
| `level_1_easy.py` | factorial, sum_list, power, reverse_string |
| `level_2_medium.py` | count_digits, sum_digits, is_palindrome, fibonacci (plain, then memoized) |
| `level_3_challenge.py` | flatten, subsets, climbing stairs, Tower of Hanoi |
| `level_4_debug.py` | Four broken functions to diagnose and fix |
| `solutions/` | Reference solutions (try first, peek last) |
| `check.py` | Small shared test runner |

## How to run

Requires Python 3.8+. From the project folder:

```bash
python level_1_easy.py
```

Each test prints `PASS` or `FAIL` with the expected and actual value. A file
exits with an error until every test passes, so you can tell when a level is done.
To check a reference solution: `python solutions/level_1_easy.py`.

## The three-question method

Before writing any recursive function, answer these out loud:

1. **Base case:** when does it stop?
2. **Smaller input:** how does each call move closer to the base case?
3. **Trust:** assuming the recursive call already works, how do I use its answer?

## Suggested schedule

- **Day 1:** Level 0, then Level 1
- **Day 2:** Level 2, then Level 4
- **Day 3:** Level 3
- **Day 4:** Redo anything you missed from a blank file, without looking at solutions

## Documenting your progress (for GitHub)

For each exercise, add a short comment or a section in a `NOTES.md` with:

- the base case and the recursive step, in one sentence each
- the time and space complexity
- one mistake you made and what fixed it

Example commit flow:

```bash
git init
git add .
git commit -m "Complete level 1: easy recursion exercises"
```

Consider committing once per level so the history shows your progress.
