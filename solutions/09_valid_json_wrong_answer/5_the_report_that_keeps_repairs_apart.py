# Exercise 9.5: The report that keeps repairs apart (about 30 minutes)
#
# Build `report(rows)`. Each row is one invoice: a `state` (`"done"`, or something else if
# it went to a person), the number of `calls`, and `right`, which is `True` or `False` if
# a person has marked it and `None` if not. Return a dictionary:
#
# - `first_time`, `repaired` and `to_a_person`: the share of all rows that were done
#   with one call, that were done with more, and that weren't done.
# - `right_first_time` and `right_repaired`: of the marked rows in that group, the share
#   that's right. `None` if none were marked.
# - `right`: your best estimate for all the rows that are done. People marked a far
#   larger part of the repaired ones, so adding up all the marks would mislead you. Take
#   each group's share, and weigh it by how many rows the group has. It's `None` if a
#   group has rows and no marks, or if nothing is done. A group with no rows doesn't
#   count.
#
# Round every share to three digits with `round(x, 3)`, and only at the end. With no rows
# at all, everything is `None`.


def report(rows):
    done = [r for r in rows if r["state"] == "done"]
    first = [r for r in done if r["calls"] == 1]
    repaired = [r for r in done if r["calls"] > 1]

    def share(part, whole):
        return part / whole if whole else None

    def right(group):
        marks = [r["right"] for r in group if r["right"] is not None]
        return share(sum(marks), len(marks))

    groups = [(len(g), right(g)) for g in (first, repaired) if g]
    known = groups and all(r is not None for _, r in groups)
    out = {
        "first_time": share(len(first), len(rows)),
        "repaired": share(len(repaired), len(rows)),
        "to_a_person": share(len(rows) - len(done), len(rows)),
        "right_first_time": right(first),
        "right_repaired": right(repaired),
        "right": None,
    }
    if known:
        out["right"] = sum(n * r for n, r in groups) / len(done)
    return {k: v if v is None else round(v, 3) for k, v in out.items()}


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def group(state, calls, size, right=0, wrong=0):
    marks = [True] * right + [False] * wrong + [None] * (size - right - wrong)
    return [{"state": state, "calls": calls, "right": mark} for mark in marks]


names = ["first_time", "repaired", "to_a_person", "right_first_time", "right_repaired", "right"]


def values(rows):
    got = report(rows)
    return [got.get(name, "it isn't there") for name in names]


day = group("done", 1, 9600, right=99, wrong=1) + group("done", 2, 384, right=65, wrong=35) + group("done", 3, 6) + group("review", 3, 10)
check("a day with 100 of each marked", values(day), [0.96, 0.039, 0.001, 0.99, 0.65, 0.977])
check("the same rows the other way round", values(day[::-1]), [0.96, 0.039, 0.001, 0.99, 0.65, 0.977])
check("what a person has marked in review doesn't count as done", values(group("done", 1, 8, right=4) + group("review", 3, 2, wrong=2)), [0.8, 0.0, 0.2, 1.0, None, 1.0])
check("one that was cut off at the first call", values(group("done", 1, 3, right=2, wrong=1) + group("cut off", 1, 1)), [0.75, 0.0, 0.25, 0.667, None, 0.667])
check("the repaired ones aren't marked yet", values(group("done", 1, 5, right=5) + group("done", 2, 5)), [0.5, 0.5, 0.0, 1.0, None, None])
check("only repaired ones", values(group("done", 3, 4, right=1, wrong=1)), [0.0, 1.0, 0.0, None, 0.5, 0.5])
check("every marked one is wrong", values(group("done", 1, 2, wrong=2)), [1.0, 0.0, 0.0, 0.0, None, 0.0])
check("nothing is done", values(group("review", 3, 2)), [0.0, 0.0, 1.0, None, None, None])
check("no rows at all", values([]), [None] * 6)
check("rounded only at the end", values(group("done", 1, 1999, right=1, wrong=2) + group("done", 2, 1999, right=1, wrong=5))[-1], 0.25)
