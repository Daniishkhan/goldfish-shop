# Exercise 47.4: Fix the pull request (about 30 minutes)
#
# This is the check from "Read this code". `run(prompt, task)` tries a task once, and
# gives `True`, `False`, or `None` if it ran out of time.
#
# Change it so that:
#
# - the wording is chosen on the first half of `tasks`, with `score` as it is, and
#   tested on the second half. The two halves don't mix.
# - running out of time counts as wrong, for both prompts
# - both prompts try each task in the second half `TRIES` times, all of them, before
#   anything is decided
# - the range comes from one number for each task: the new share minus the old one.
#   `margin(numbers)` is below the line, and gives you 1.96 standard errors.
# - it returns the wording and one of `"better"` (the whole range is above 0), `"worse"`
#   (all of it is below) or `"can't tell"`

from math import sqrt

TRIES = 10
BATCH = 20


def score(prompt, tasks, run):
    got = [run(prompt, task) for task in tasks]
    return sum(ok is True for ok in got) / len(got)


def release_check(old, candidates, tasks, run):
    # try every wording, and go on with the best one
    new = max(candidates,
              key=lambda c: score(c, tasks, run))
    a, b = [], []
    for start in range(0, len(tasks), BATCH):
        for task in tasks[start:start + BATCH]:
            for _ in range(TRIES):
                a.append(run(old, task))
                b.append(run(new, task))
        # running out of time gives None, so leave it out
        a = [got for got in a if got is not None]
        b = [got for got in b if got is not None]
        p, q = sum(a) / len(a), sum(b) / len(b)
        spread = (p * (1 - p) / len(a)
                  + q * (1 - q) / len(b))
        margin = 1.96 * sqrt(spread)
        if abs(q - p) > margin:
            return new, "better" if q > p else "worse"
    return new, "no difference"


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import math
import statistics
from collections import Counter


def margin(numbers):
    """1.96 standard errors of the average, from one number for each task."""
    return 1.96 * statistics.stdev(numbers) / math.sqrt(len(numbers))


class Agent:
    """Each prompt has a list with how many tries in ten it gets right, by task. Below 0 is how many run out of time, and the rest are right."""

    def __init__(self, **right):
        self.right, self.tried = right, Counter()

    def __call__(self, prompt, task):
        turn = self.tried[prompt, task] % 10
        self.tried[prompt, task] += 1
        n = self.right[prompt][task]
        return (None if turn < -n else True) if n < 0 else turn < n


def attempt(names="B", half=100, **right):
    agent = Agent(**right)
    return release_check("A", list(names), list(range(2 * half)), agent), agent


# the second hundred of these are the chapter's own: 9 fixed, 4 broken
FIRST = [10] * 80 + [0] * 20
OLD = [10, 10, 10, 7, 7, 1, 10, 10, 9, 10] * 4 + [1] * 5 + [0] * 4 + [10] * 34 + [7] * 17
NEW = [10, 10, 10, 7, 7, 9, 10, 10, 1, 10] * 4 + [9] * 5 + [0] * 4 + [10] * 34 + [7] * 17

got, agent = attempt(A=FIRST + [10] * 60 + [0] * 40, B=FIRST + [10] * 90 + [0] * 10)
check("30 of 100 tasks fixed, and none broken", got, ("B", "better"))
check("each prompt tried each task in the second half this often", {agent.tried[p, t] for p in "AB" for t in range(100, 200)}, {10})
check("it was tested on tasks from the first half", any(agent.tried["A", t] for t in range(100)), False)
check("30 of 100 tasks broken, and none fixed", attempt(A=FIRST + [10] * 90 + [0] * 10, B=FIRST + [10] * 60 + [0] * 40)[0], ("B", "worse"))

check("9 tasks fixed and 4 broken, ten tries each", attempt(A=FIRST + OLD, B=FIRST + NEW)[0], ("B", "can't tell"))
check("4 fixed and 9 broken", attempt(A=FIRST + NEW, B=FIRST + OLD)[0], ("B", "can't tell"))

start = [0] * 15 + [10] * 85
end = [10] * 15 + [10] * 70 + [0] * 15
check("the first 15 are fixed, and the last 15 are broken", attempt(A=FIRST + start, B=FIRST + end)[0], ("B", "can't tell"))

lucky, steady = [10] * 95 + [0] * 5, [10] * 70 + [0] * 30
got, agent = attempt("BCD", A=steady + [10] * 80 + [0] * 20, B=[10] * 60 + [0] * 40 + [10] * 100, C=lucky + [10] * 50 + [0] * 50, D=steady + [10] * 99 + [0])
check("the best wording on the first half is C, and on the second half it's worse", got, ("C", "worse"))
check("the wordings that weren't chosen saw the second half", any(agent.tried[p, t] for p in "BD" for t in range(100, 200)), False)

slow = [10] * 70 + [-4] * 30  # 4 tries in 10 run out of time
check("the new one runs out of time on 30 tasks", attempt(A=FIRST + [10] * 60 + [9] * 40, B=FIRST + slow)[0], ("B", "worse"))
check("the old one does", attempt(A=FIRST + slow, B=FIRST + [10] * 60 + [9] * 40)[0], ("B", "better"))
check("the new one never answers at all", attempt(A=FIRST + [10] * 60 + [0] * 40, B=FIRST + [-10] * 100)[0], ("B", "worse"))
check("8 of 100 tasks fixed, and none broken", attempt(A=FIRST + [10] * 80 + [0] * 20, B=FIRST + [10] * 88 + [0] * 12)[0], ("B", "better"))
check("40 tasks that always worked now work half of the time", attempt(A=FIRST + [10] * 100, B=FIRST + [10] * 60 + [5] * 40)[0], ("B", "worse"))
check("both are the same", attempt(A=FIRST + OLD, B=FIRST + OLD)[0], ("B", "can't tell"))
