# Exercise 47.5: The bootstrap, for tasks in families (about 30 minutes)
#
# Build the comparison that you'd put in your own tools. Some of your tasks belong
# together, like 20 questions about one contract, and `family` says which: `{"task-1":
# "contract-A", …}`.
#
# `old` and `new` are `{task: [1, 0, 1, …]}`, one number for each try. They have the same
# tasks, maybe in another order, and not always as many tries.
#
# `compare(old, new, family, draws, seed)` returns `(gain, low, high)`, as shares:
#
# - Each task's gain is its new share minus its old one, and every task counts the same.
#   `gain` is the average over all the tasks.
# - For one draw, pick whole families at random, as many as there are, and put each one
#   back before you pick the next. Take all the tasks of each family that you picked, as
#   often as you picked it. The result is the average gain over those tasks.
# - `low` and `high` are the ends of the middle 95% of the draws.
#
# Use `random.Random(seed)`, so that it gives the same answer twice. The checks allow for
# a little luck.

import random


def compare(old, new, family, draws=2_000, seed=47):
    def share(tries):
        return sum(tries) / len(tries)

    families = {}
    for task in old:
        gain = share(new[task]) - share(old[task])
        families.setdefault(family[task], []).append(gain)
    piles = [(sum(gains), len(gains))
             for gains in families.values()]

    def average(piles):
        total = sum(gain for gain, _ in piles)
        return total / sum(size for _, size in piles)

    dice = random.Random(seed)
    means = sorted(
        average(dice.choices(piles, k=len(piles)))
        for _ in range(draws))
    cut = draws // 40
    return average(piles), means[cut], means[-cut - 1]


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def runs(*groups):
    """Each group: how many tasks, then the old and the new tries. The new run comes back in another order."""
    rows = [(f"task-{i}", old, new) for i, (old, new) in enumerate((o, n) for many, o, n in groups for _ in range(many))]
    return {t: o for t, o, _ in rows}, {t: n for t, _, n in reversed(rows)}


def tries(right, of=10):
    return [1] * right + [0] * (of - right)


def near(got, wanted, by):
    """What was wanted, if it's close enough. Otherwise what you got."""
    ok = len(got) == 3 and all(abs(g - w) <= by for g, w in zip(got, wanted))
    return wanted if ok else tuple(round(g, 3) for g in got)


def alone(tasks):
    return {task: task for task in tasks}


ALWAYS, NEVER = tries(10), tries(0)
old, new = runs((58, ALWAYS, ALWAYS), (4, NEVER, NEVER), (25, tries(7), tries(7)), (9, tries(1), tries(9)), (4, tries(9), tries(1)))
got = compare(old, new, alone(old))
check("the chapter's 100 tasks, each in a family of its own", near(got, (0.04, -0.016, 0.096), 0.0085), (0.04, -0.016, 0.096))
uneven = ({i: tries(i % 5, of=5 + i % 4) for i in range(60)}, {i: tries(i % 6, of=6 + i % 7) for i in range(60)})
check("60 shaky tasks, with 5 to 12 tries", near(compare(*uneven, alone(uneven[0])), (-0.025, -0.104, 0.055), 0.0065), (-0.025, -0.104, 0.055))
check("the same call gives the same answer", compare(*uneven, alone(uneven[0])) == compare(*uneven, alone(uneven[0])), True)
check("two versions that are the same", near(compare(old, old, alone(old)), (0, 0, 0), 1e-9), (0, 0, 0))

old, new = runs((40, ALWAYS, ALWAYS), (50, NEVER, NEVER), (10, NEVER, ALWAYS))
check("half of the tasks are hard for both, and 10 are fixed", near(compare(old, new, alone(old)), (0.10, 0.05, 0.16), 0.015), (0.10, 0.05, 0.16))

old, new = runs((65, ALWAYS, ALWAYS), (25, NEVER, ALWAYS), (10, ALWAYS, NEVER))
contract = {f"task-{i}": f"contract-{i // 5}" for i in range(100)}
check("20 contracts with 5 questions each: 5 fixed and 2 broken, whole", near(compare(old, new, contract), (0.15, -0.10, 0.40), 0.055), (0.15, -0.10, 0.40))

old, new = runs((40, NEVER, ALWAYS), (60, ALWAYS, ALWAYS))
big = {f"task-{i}": "the big one" if i < 40 else f"contract-{i}" for i in range(100)}
gain, low, high = compare(old, new, big)
check("one contract has 40 questions, and all of them are fixed: the gain", round(gain, 3), 0.4)
check("some draws miss that contract, so the low end is", round(low, 3), 0.0)
check("and some have it three times, so the high end is", 0.60 <= high <= 0.75 or round(high, 3), True)

old, new = runs((50, tries(1, of=1), tries(5)), (50, tries(0, of=4), tries(5)))
check("not as many tries on both sides", near(compare(old, new, alone(old)), (0.0, -0.098, 0.098), 0.02), (0.0, -0.098, 0.098))
