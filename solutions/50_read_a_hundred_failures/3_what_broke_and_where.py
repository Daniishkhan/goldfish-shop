# Exercise 50.3: What broke, and where (about 20 minutes)
#
# Three people have read the failed runs and written down every mistake that they saw, in
# no order. So a run can have several notes, and the same mistake can be in there twice.
#
# Write `table`. For each run, use only the first mistake that was never put right: the
# lowest `step` where `put_right` is `False`. Give back how often each type was the first
# one, by step, like `{"ignored the page": {3: 2, 4: 1}}`. A run whose mistakes were all
# put right isn't in the table.


def table(notes):
    """Each note has a run, a step, a type and put_right."""
    first = {}
    for note in notes:
        if note["put_right"]:
            continue
        run, step = note["run"], note["step"]
        if run not in first or step < first[run]["step"]:
            first[run] = note
    counts = {}
    for note in first.values():
        steps = counts.setdefault(note["type"], {})
        steps[note["step"]] = steps.get(note["step"], 0) + 1
    return counts


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def note(run, step, type, put_right=False):
    return {"run": run, "step": step, "type": type, "put_right": put_right}


def plain(counts):
    return {type: dict(sorted(steps.items())) for type, steps in sorted(counts.items())}


MISSED, IGNORED, DATE = "search missed it", "ignored the page", "wrong date sum"

check("one run with one mistake", plain(table([note(17, 3, IGNORED)])), {IGNORED: {3: 1}})
check("the later mistake was written down first", plain(table([note(17, 4, DATE), note(17, 3, IGNORED)])), {IGNORED: {3: 1}})
check("the first one was put right", plain(table([note(17, 1, MISSED, True), note(17, 4, DATE), note(17, 3, IGNORED)])), {IGNORED: {3: 1}})
check("two people saw the same mistake", plain(table([note(5, 2, MISSED), note(5, 2, MISSED), note(5, 6, DATE)])), {MISSED: {2: 1}})
check("everything was put right", plain(table([note(8, 1, MISSED, True), note(8, 2, IGNORED, True)])), {})
everything = [
    note(1, 5, DATE), note(2, 1, MISSED), note(3, 3, IGNORED), note(1, 3, IGNORED), note(4, 2, MISSED, True), note(2, 4, DATE),
    note(4, 10, DATE), note(4, 9, IGNORED), note(5, 3, IGNORED), note(3, 1, MISSED, True), note(6, 2, DATE), note(6, 2, DATE), note(7, 1, MISSED),
]
check("seven runs", plain(table(everything)), {IGNORED: {3: 3, 9: 1}, MISSED: {1: 2}, DATE: {2: 1}})
check("no notes at all", plain(table([])), {})
