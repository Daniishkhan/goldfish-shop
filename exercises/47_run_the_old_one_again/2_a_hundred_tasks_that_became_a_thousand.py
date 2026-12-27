# Exercise 47.2: A hundred tasks that became a thousand (about 10 minutes)
#
# `score` takes the results of an eval: for each task, a list with `True` or `False` for
# each try. It gives back the score and its margin, both as shares, so 0.08 is 8 points.
#
# The score is right as long as every task had the same number of tries. The margin gets
# smaller each time you run the same tasks again. Fix both:
#
# - Every task counts the same, however many tries it had.
# - The margin is worked out from one number for each task: 1.96 times their standard
#   deviation, divided by the square root of how many tasks there are.

from math import sqrt
from statistics import mean, stdev


def score(results: dict[str, list[bool]]):
    tries = [ok for task in results.values() for ok in task]
    margin = 1.96 * stdev(tries) / sqrt(len(tries))
    return mean(tries), margin


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def look(results):
    share, margin = score(results)
    return round(share, 2), round(margin, 2)


def pile(*groups):
    """Each group: how many tasks, how many tries were right, how many were wrong."""
    kinds = [kind for kind in groups for _ in range(kind[0])]
    return {f"task-{i}": [True] * right + [False] * wrong for i, (_, right, wrong) in enumerate(kinds)}


check("100 tasks, one try each, 80 right", look(pile((80, 1, 0), (20, 0, 1))), (0.8, 0.08))
check("the same 100, ten tries each, and every try goes the same way", look(pile((80, 10, 0), (20, 0, 10))), (0.8, 0.08))
check("and with 100 tries each", look(pile((80, 100, 0), (20, 0, 100))), (0.8, 0.08))
check("400 tasks, one try each", look(pile((320, 1, 0), (80, 0, 1))), (0.8, 0.04))
check("half of the tasks are shaky", look(pile((50, 10, 0), (50, 5, 5))), (0.75, 0.05))
check("one task was tried 50 times and always failed, 49 were tried once", look(pile((49, 1, 0), (1, 0, 50))), (0.98, 0.04))
