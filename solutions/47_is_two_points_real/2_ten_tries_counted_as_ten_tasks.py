# Exercise 47.2: Ten tries counted as ten tasks
#
# Each of the 10 tasks was run 10 times. The function flattens all 100 trial booleans into
# one list, pretending you tested 100 independent tasks and shrinking the standard error
# by more than three times. Fix `standard_error` so it aggregates each task to its mean
# first, then computes the standard error across tasks.

import math


def standard_error(tasks: list[list[int]]) -> float:
    task_means = [sum(trials) / len(trials) for trials in tasks]
    n = len(task_means)
    mean = sum(task_means) / n
    var = sum((x - mean) ** 2 for x in task_means) / (n - 1)
    return math.sqrt(var / n)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


# 8 tasks always pass, 2 tasks always fail (10 trials each)
runs = [[1] * 10 for _ in range(8)] + [[0] * 10 for _ in range(2)]
se = standard_error(runs)
print(f"SE = {se:.4f}")
check("uses n=10 tasks, not 100 trials", round(se, 4), 0.1333)
