# Exercise 50.5: Two fixes that need each other (about 40 minutes)
#
# You've put mistakes right by hand and let the runs go on, so for each failed run you
# know everything that stands between it and a right answer. A run comes out right only if
# all of those are fixed.
#
# Write two functions:
#
# - `rescued(runs, fixed)` counts the runs that come out right once every type in
#   `fixed` is gone.
# - `plan(runs, days, budget)` gives back the set of types to fix. `days` says how long
#   each fix takes. Together they may take at most `budget` days, and they should rescue
#   as many runs as possible. If two plans rescue equally many, take the one with fewer
#   days. A type that isn't in `days` can't be fixed.
#
# There are never more than eight types in `days`, so you can try every combination.

from itertools import combinations


def rescued(runs: list[set[str]], fixed: set[str]) -> int:
    return sum(stops <= fixed for stops in runs)


def plan(runs, days: dict[str, int], budget: int) -> set[str]:
    best, best_score = set(), (0, 0)
    for size in range(len(days) + 1):
        for some in combinations(days, size):
            cost = sum(days[kind] for kind in some)
            score = (rescued(runs, set(some)), -cost)
            if cost <= budget and score > best_score:
                best, best_score = set(some), score
    return best


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


CHAPTER = [{"page"}] * 27 + [{"page", "date"}] * 33 + [{"search"}] * 10 + [{"search", "page"}] * 12 + [{"date"}] * 8 + [{"steps"}] * 5
DAYS = {"page": 5, "search": 20, "date": 1, "steps": 3}

check("fix how it uses the page", rescued(CHAPTER, {"page"}), 27)
check("fix the date sum", rescued(CHAPTER, {"date"}), 8)
check("fix both", rescued(CHAPTER, {"page", "date"}), 68)
check("fix nothing", rescued(CHAPTER, set()), 0)
check("a fix that no run needs", rescued(CHAPTER, {"date", "tone"}), 8)

check("one day", plan(CHAPTER, DAYS, 1), {"date"})
check("five days: the biggest type by itself, or two small ones?", plan(CHAPTER, DAYS, 5), {"page"})
check("six days", plan(CHAPTER, DAYS, 6), {"page", "date"})
check("no days", plan(CHAPTER, DAYS, 0), set())
check("a month", plan(CHAPTER, DAYS, 26), {"page", "date", "search"})

check("there's time for everything", plan([{"a"}] * 5 + [{"a", "b"}], {"a": 1, "b": 1}, 9), {"a", "b"})

PAIR = [{"a", "b"}] * 9 + [{"c"}] * 4 + [{"d"}] * 3
check("neither half of a pair is worth anything alone", plan(PAIR, {"c": 1, "d": 1, "a": 1, "b": 1}, 2), {"a", "b"})
check("with a day more", plan(PAIR, {"c": 1, "d": 1, "a": 1, "b": 1}, 3), {"a", "b", "c"})
check("the same number of runs, in fewer days", plan([{"a"}] * 5 + [{"b"}] * 5, {"a": 3, "b": 2}, 4), {"b"})
check("don't spend days that rescue no run", plan([{"a"}] * 5, {"b": 1, "a": 1}, 10), {"a"})
check("a type that can't be fixed", plan([{"model"}] * 50 + [{"model", "a"}] * 9 + [{"b"}], {"a": 1, "b": 1}, 1), {"b"})
check("three that only work together", plan([{"a", "b", "c"}] * 12 + [{"d"}] * 6 + [{"e"}] * 5, {"d": 1, "e": 1, "a": 1, "b": 1, "c": 1}, 3), {"a", "b", "c"})
