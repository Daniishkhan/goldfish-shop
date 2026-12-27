# Exercise 47.3: What did it fix, and what did it break? (about 15 minutes)
#
# `old` and `new` hold one result for each task, by its ID: `{"refund-1": True, …}`. Write
# `compare(old, new)`. It returns three things:
#
# - the IDs of the tasks that the new version fixed, sorted
# - the IDs of the ones that it broke, sorted
# - how often fair coins would split that unevenly or worse, in either direction,
#   rounded to 3 places. It's never more than 1, and if nothing changed, it's 1.0.
#
# If the two don't have exactly the same tasks, raise a `ValueError`. A missing task may
# be one that crashed.

from math import comb


def compare(old: dict[str, bool], new: dict[str, bool]):
    if old.keys() != new.keys():
        raise ValueError("these aren't the same tasks")
    fixed = sorted(t for t in old if new[t] and not old[t])
    broke = sorted(t for t in old if old[t] and not new[t])
    tosses = len(fixed) + len(broke)
    most = max(len(fixed), len(broke))
    ways = sum(comb(tosses, heads)
               for heads in range(most, tosses + 1))
    chance = min(1.0, 2 * ways / 2**tosses)
    return fixed, broke, round(chance, 3)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def runs(right, wrong, fixed, broke):
    """The new run has its tasks in another order, as it would if they ran at the same time."""
    kinds = [("r", right, True, True), ("w", wrong, False, False), ("f", fixed, False, True), ("b", broke, True, False)]
    rows = [(f"{k}{i:02}", o, n) for k, many, o, n in kinds for i in range(many)]
    return {t: o for t, o, _ in rows}, {t: n for t, _, n in reversed(rows)}


def look(*counts):
    fixed, broke, chance = compare(*runs(*counts))
    return len(fixed), len(broke), chance


check("two were fixed, and one broke", compare(*runs(3, 1, 2, 1))[:2], (["f00", "f01"], ["b00"]))
check("Monday", look(71, 7, 13, 9), (13, 9, 0.523))
check("the same split, the other way round", look(71, 7, 9, 13), (9, 13, 0.523))
check("12 against 2", look(80, 6, 12, 2), (12, 2, 0.013))
check("the same 12 against 2, in a pile of 1,000", look(900, 86, 12, 2), (12, 2, 0.013))
check("6 against 0", look(10, 0, 6, 0), (6, 0, 0.031))
check("3 against 3 is as even as it gets", look(10, 0, 3, 3), (3, 3, 1.0))
check("nothing changed", look(90, 10, 0, 0), (0, 0, 1.0))


def refuses(old, new):
    try:
        compare(old, new)
    except ValueError:
        return True
    return False


old, new = runs(5, 2, 2, 1)
check("a task is missing from the new run", refuses(old, {t: ok for t, ok in new.items() if t != "b00"}), True)
check("a task is missing from the old run", refuses({t: ok for t, ok in old.items() if t != "f00"}, new), True)
check("as many tasks, but not the same ones", refuses(old, {("x" if t == "b00" else t): ok for t, ok in new.items()}), True)
