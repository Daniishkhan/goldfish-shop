# Exercise 39.5: Monday's report (about 20 minutes)
#
# Write the report that would have shown the hole. `rows` has every file that went into
# the run, finished or not. One of them looks like this: `{"id": 812, "state": "dead",
# "pages": 120, "money": 21000}`. `marks` is a person's verdict on a sample of the
# finished ones, by `id`: `True` if the answer was right, `False` if it was wrong.
#
# `report(rows, marks)` returns a dict with these keys. Round each share to 3 places.
#
# - `files`: how many went in
# - `done`, `review`, `dead` and `unfinished`: how many ended in each state. Anything
#   that isn't in one of the first three is `unfinished`.
# - `right`: of the marked files, the share that's right. If nothing was marked, it's
#   `None`. "We haven't looked" isn't 0%, and it isn't 100%.
# - `at_least`: the share of all the files that's right, if every file that isn't `done`
#   turns out wrong
# - `at_most`: the same, if every file that isn't `done` turns out right. Both are
#   `None` when `right` is. (These two only allow for the files that aren't done. They
#   don't allow for the sample being small.)
# - `money_done`: the share of the money that's in `done` files
# - `done_by_size`: for each size in `SIZES`, the share of its files that are `done`.
#   Leave out a size that has no files.

SIZES = {
    "under 50 pages": (0, 50),
    "50 to 99": (50, 100),
    "100 and over": (100, 10**9),
}


def report(rows: list[dict], marks: dict[int, bool]) -> dict:
    files = len(rows)
    states = [r["state"] for r in rows]
    ended = ("done", "review", "dead")
    count = {state: states.count(state) for state in ended}
    done = count["done"] / files
    right = sum(marks.values()) / len(marks) if marks else None
    at_least = None if right is None else right * done
    at_most = None if right is None else at_least + (1 - done)

    def share(x):
        return None if x is None else round(x, 3)

    by_size = {}
    for size, (low, high) in SIZES.items():
        these = [r for r in rows if low <= r["pages"] < high]
        if these:
            ok = [r for r in these if r["state"] == "done"]
            by_size[size] = share(len(ok) / len(these))

    money = sum(r["money"] for r in rows)
    kept = sum(r["money"] for r in rows if r["state"] == "done")
    return {
        "files": files,
        **count,
        "unfinished": files - sum(count.values()),
        "right": share(right),
        "at_least": share(at_least),
        "at_most": share(at_most),
        "money_done": share(kept / money),
        "done_by_size": by_size,
    }


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def files(first, states, pages, money):
    return [{"id": first + i, "state": s, "pages": pages, "money": money} for i, s in enumerate(states)]


def look(result, *keys):
    return {key: result.get(key, "missing") for key in keys}


# The weekend, at a thousandth of the size
rows = files(1, ["done"] * 1700, 12, 1_000) + files(1701, ["done"] * 260, 70, 1_000) + files(1961, ["dead"] * 39, 120, 21_000) + files(2000, ["dead"], 100, 21_000)
marks = {id: id > 4 for id in range(1, 201)}  # 200 were marked, and 4 were wrong
got = report(rows, marks)
check("what ended where", look(got, "files", "done", "review", "dead", "unfinished"), {"files": 2000, "done": 1960, "review": 0, "dead": 40, "unfinished": 0})
check("what the old report said", look(got, "right"), {"right": 0.98})
check("what it should have said", look(got, "at_least", "at_most"), {"at_least": 0.96, "at_most": 0.98})
check("the money", look(got, "money_done"), {"money_done": 0.7})
check("and the hole", look(got, "done_by_size"), {"done_by_size": {"under 50 pages": 1.0, "50 to 99": 1.0, "100 and over": 0.0}})

# A run that's still going, and nothing has been marked
rows = files(1, ["done", "paused"], 49, 10) + files(3, ["running", "done", "review"], 50, 10) + files(6, ["done"], 99, 30)
got = report(rows, {})
check("a run that's still going", look(got, "files", "done", "review", "dead", "unfinished"), {"files": 6, "done": 3, "review": 1, "dead": 0, "unfinished": 2})
check("money in review isn't done", look(got, "money_done"), {"money_done": 0.625})
check("nothing marked yet", look(got, "right", "at_least", "at_most"), {"right": None, "at_least": None, "at_most": None})
check("49 pages, 50 and 99", look(got, "done_by_size"), {"done_by_size": {"under 50 pages": 0.5, "50 to 99": 0.5}})

# Two of the three that were marked are right
got = report(rows, {1: True, 4: True, 6: False})
check("two right out of three", look(got, "right", "at_least", "at_most"), {"right": 0.667, "at_least": 0.333, "at_most": 0.833})

# Everything that was marked was wrong
got = report(rows, {1: False, 4: False})
check("all wrong isn't the same as not marked", look(got, "right", "at_least", "at_most"), {"right": 0.0, "at_least": 0.0, "at_most": 0.5})
