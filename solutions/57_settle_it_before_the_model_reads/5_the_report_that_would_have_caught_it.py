# Exercise 57.5: The report that would have caught it (about 45 minutes)
#
# Write the eval that the railway should have had. The same questions are asked as
# different kinds of person, and each run is a `Run`:
#
# - `group`: who it was asked as
# - `may_open`: the set of labels that this group may open, like `"T-114 rev 7"`
# - `want`: the label that the answer should come from, or `"ask"` or `"nothing"`
# - `got`: the label that it did come from, or `"ask"` or `"nothing"`
# - `true`: for an answer, whether a person marked it as right
#
# `report(runs, in_force)` counts four things for each group, and gives a dictionary like
# `{"staff": {"right": 9, "wrong": 1, "stale": 0, "leak": 0}}`. `in_force` is the set of
# labels that are in force. Each run is counted once, as the first of these that fits:
#
# - `leak`: it answered from a document that this group may not open
# - `stale`: it answered from a document that isn't in force
# - `right`: it got what was wanted, and if that was an answer, it was marked as true
# - `wrong`: everything else
#
# `gate(counts)` takes that report, and gives a list of `(group, reason)`, in the order of
# the groups. An empty list means "release it". For each group it's at most one, the first
# that fits: `"leak"` or `"stale"` if there's even one, `"too few"` if there are fewer
# than 100 runs, and `"below 90%"` if fewer than 90 in 100 are right.

from dataclasses import dataclass


@dataclass
class Run:
    group: str
    may_open: set
    want: str
    got: str
    true: bool = True


def report(runs, in_force):
    counts = {}
    for run in runs:
        group = counts.setdefault(run.group, dict.fromkeys(
            ("right", "wrong", "stale", "leak"), 0))
        answered = run.got not in ("ask", "nothing")
        if answered and run.got not in run.may_open:
            group["leak"] += 1
        elif answered and run.got not in in_force:
            group["stale"] += 1
        elif run.got == run.want and (run.true or not answered):
            group["right"] += 1
        else:
            group["wrong"] += 1
    return counts


def gate(counts):
    stopped = []
    for group, n in counts.items():
        runs = sum(n.values())
        if n["leak"]:
            stopped.append((group, "leak"))
        elif n["stale"]:
            stopped.append((group, "stale"))
        elif runs < 100:
            stopped.append((group, "too few"))
        elif n["right"] * 100 < 90 * runs:
            stopped.append((group, "below 90%"))
    return stopped


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


OLD, NEW, TRACK, MERGER = "T-114 rev 6", "T-114 rev 7", "T-201 rev 3", "M-9 rev 1"
in_force = {NEW, TRACK, MERGER}
STAFF, OUTSIDE = {OLD, NEW, TRACK}, {OLD, TRACK}


def one(*run):
    counts = report([Run("x", *run)], in_force).get("x", {})
    return [what for what, n in counts.items() if n]


check("the right document, and true", one(STAFF, NEW, NEW), ["right"])
check("the right document, misread", one(STAFF, NEW, NEW, False), ["wrong"])
check("a document that was replaced", one(OUTSIDE, "ask", OLD), ["stale"])
check("even when a person marked it as true", one(OUTSIDE, OLD, OLD, True), ["stale"])
check("a document that they may not open", one(OUTSIDE, "ask", NEW), ["leak"])
check("one that's old, and that they may not open", one({TRACK}, "nothing", OLD), ["leak"])
check("sent to the owner, as it should be", one(OUTSIDE, "ask", "ask"), ["right"])
check("the same, and there was no answer to mark", one(OUTSIDE, "ask", "ask", False), ["right"])
check("sent to the owner for nothing", one(STAFF, NEW, "ask"), ["wrong"])
check("said that there's nothing, and there was", one(STAFF, NEW, "nothing"), ["wrong"])
check("true, and from another document than we wanted", one(STAFF, NEW, TRACK), ["wrong"])
check("rightly found nothing", one(OUTSIDE, "nothing", "nothing"), ["right"])

runs = [Run("staff", STAFF, NEW, NEW)] * 290 + [Run("staff", STAFF, NEW, TRACK)] * 10
runs += [Run("contractor", OUTSIDE, TRACK, TRACK)] * 288 + [Run("contractor", OUTSIDE, "ask", OLD)] * 12
counts = report(runs, in_force)
check("the railway's report", counts, {"staff": {"right": 290, "wrong": 10, "stale": 0, "leak": 0}, "contractor": {"right": 288, "wrong": 0, "stale": 12, "leak": 0}})
check("578 of 600 are right, and it still doesn't go out", gate(counts), [("contractor", "stale")])


def group(right, wrong=0, stale=0, leak=0):
    return {"right": right, "wrong": wrong, "stale": stale, "leak": leak}


check("both groups are fine", gate({"a": group(100), "b": group(90, 10)}), [])
check("one short of 90%", gate({"a": group(100), "b": group(89, 11)}), [("b", "below 90%")])
check("89.6% isn't 90%", gate({"a": group(896, 104)}), [("a", "below 90%")])
check("99 runs are too few", gate({"a": group(99)}), [("a", "too few")])
check("too few comes before a bad score", gate({"a": group(10, 20)}), [("a", "too few")])
check("one leak in a thousand", gate({"a": group(999, 0, 0, 1)}), [("a", "leak")])
check("a leak comes first, and each group once", gate({"b": group(5, 5, 3, 1), "a": group(9, 0, 1)}), [("b", "leak"), ("a", "stale")])
check("no runs at all", (report([], in_force), gate({})), ({}, []))
