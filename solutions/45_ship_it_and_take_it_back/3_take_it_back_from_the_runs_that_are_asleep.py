# Exercise 45.3: Take it back from the runs that are asleep (about 20 minutes)
#
# Write what the team in the opening story didn't have. `runs` is a list like `{"id": 7,
# "release": "v42", "state": "asleep"}`, and a run's state is `asleep`, `held` or `done`.
# `releases` has the bundle for each name, and `stopped` is a set of names.
#
# `take_back(runs, releases, stopped, bad, good)` does this:
#
# - It adds `bad` to `stopped`.
# - Each `asleep` run on `bad` moves to `good`, if the prompt is all that differs
#   between the two bundles. The run then also gets `"was": bad`, so that you can find it
#   later.
# - If anything else differs, those runs stay on `bad`, and their state becomes `held`.
#   A part that only one of the bundles has is a difference too.
# - It leaves every other run alone.
# - It returns a dict with three lists of ids, in the order of `runs`: `moved`, `held`,
#   and `check`, for the runs that were already done on `bad`. A person has to look at
#   those.
#
# `may_pay(answered_by, stopped)` says whether a refund may still go out, when
# `answered_by` is the release that decided on it.


def take_back(runs, releases, stopped, bad, good):
    stopped.add(bad)
    a, b = releases[bad], releases[good]
    parts = set(a) | set(b)
    differ = {p for p in parts if a.get(p) != b.get(p)}
    report = {"moved": [], "held": [], "check": []}
    for run in runs:
        if run["release"] != bad:
            continue
        if run["state"] == "done":
            report["check"].append(run["id"])
        elif run["state"] == "asleep":
            if differ <= {"prompt"}:
                run["release"], run["was"] = good, bad
                report["moved"].append(run["id"])
            else:
                run["state"] = "held"
                report["held"].append(run["id"])
    return report


def may_pay(answered_by, stopped):
    return answered_by not in stopped


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import copy

BUNDLE = {"image": "sha256:9f2c", "model": "big-model-2026-10", "tools": ["find_order", "refund"], "prompt": "a broken product"}
releases = {
    "v40": {**BUNDLE, "image": "sha256:77aa"},
    "v41": BUNDLE,
    "v42": {**BUNDLE, "prompt": "a damaged product"},
    "v43": {**BUNDLE, "prompt": "a damaged product", "tools": ["find_order", "refund", "find_photos"]},
    "v44": {**BUNDLE, "prompt": "a damaged product", "max_steps": 30},
}
kept = copy.deepcopy(releases)


def some_runs(bad):
    return [
        {"id": 5, "release": bad, "state": "asleep"},
        {"id": 2, "release": "v41", "state": "asleep"},
        {"id": 9, "release": bad, "state": "done"},
        {"id": 1, "release": bad, "state": "asleep"},
        {"id": 7, "release": "v41", "state": "done"},
        {"id": 4, "release": "v40", "state": "asleep"},
        {"id": 3, "release": bad, "state": "held"},
    ]


def find(runs, id):
    return next(run for run in runs if run["id"] == id)


runs, stopped = some_runs("v42"), {"v17"}
report = take_back(runs, releases, stopped, "v42", "v41")
check("only the prompt differs", report, {"moved": [5, 1], "held": [], "check": [9]})
check("the bad release is stopped, and so is the one from last month", stopped, {"v17", "v42"})
check("a run that was asleep", find(runs, 1), {"id": 1, "release": "v41", "state": "asleep", "was": "v42"})
check("a finished run keeps the name of the release that did it", find(runs, 9), {"id": 9, "release": "v42", "state": "done"})
check("a run on another release", find(runs, 4), {"id": 4, "release": "v40", "state": "asleep"})
check("a run that a person is holding already", find(runs, 3), {"id": 3, "release": "v42", "state": "held"})

runs, stopped = some_runs("v43"), set()
report = take_back(runs, releases, stopped, "v43", "v41")
check("a tool differs as well", report, {"moved": [], "held": [5, 1], "check": [9]})
check("so a run that was asleep waits for a person", find(runs, 5), {"id": 5, "release": "v43", "state": "held"})
check("a run on the good release is still asleep", find(runs, 2), {"id": 2, "release": "v41", "state": "asleep"})

report = take_back(some_runs("v44"), releases, set(), "v44", "v41")
check("the bad one has a part that the good one doesn't", report.get("held"), [5, 1])
report = take_back(some_runs("v41"), releases, set(), "v41", "v44")
check("and the other way round", report.get("held"), [5, 2, 1])
check("the bundles are as they were", releases, kept)

check("may v41 pay?", may_pay("v41", {"v42"}), True)
check("may v42?", may_pay("v42", {"v17", "v42"}), False)
