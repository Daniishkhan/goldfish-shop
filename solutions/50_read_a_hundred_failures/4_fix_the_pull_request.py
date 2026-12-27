# Exercise 50.4: Fix the pull request (about 30 minutes)
#
# This is the weekly report from "Read this code". It has to stand up to a week in which
# the model that sorts the runs gets some of them wrong.
#
# - Read 100 failed runs, or all of them if there are fewer. Pick them at random with
#   `random.Random(week)`, so that the same week always gives the same runs.
# - Show the model every step, and add `"something else"` to the kinds that it may
#   choose from.
# - `model.sort` also gives you a `step`, counted from 1, and a `quote`. Count a verdict
#   only if its kind is one of the three in `KINDS`, that step exists, and the quote is in
#   it. An empty quote doesn't count.
# - Every other run goes to a person: put its `id` in `for_people`.
# - What's called `gain` is a promise that this function can't keep. The number may
#   stay, but call it `at_most`. It's worked out from the runs that were read, as before.

import random
from collections import Counter

KINDS = ["search missed it", "ignored the page",
         "wrong date sum"]


def weekly_report(runs, model, week):
    failed = [run for run in runs if not run["passed"]]
    rng = random.Random(week)
    to_read = rng.sample(failed, min(100, len(failed)))
    counts, for_people = Counter(), []
    for run in to_read:
        steps = run["steps"]
        said = model.sort(
            question=run["question"],
            right_answer=run["right_answer"],
            steps=steps,
            kinds=[*KINDS, "something else"])
        kind, step = said["kind"], said["step"]
        quote = said["quote"]
        real = (1 <= step <= len(steps)
                and quote and quote in steps[step - 1])
        if kind in KINDS and real:
            counts[kind] += 1
        else:
            for_people.append(run["id"])
    points = 100 * len(failed) / len(runs) / len(to_read)
    return {
        "title": f"Why runs failed in week {week}",
        "counts": counts,
        "for_people": for_people,
        "at_most": {k: n * points for k, n in counts.items()},
    }


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


MISSED, IGNORED, DATE = "search missed it", "ignored the page", "wrong date sum"


class Model:
    """A stand-in. It knows what went wrong in each run, if it's shown the step where that happened."""

    def __init__(self, truth, odd=None):
        self.truth, self.odd, self.read, self.kinds = truth, odd or {}, [], None

    def sort(self, question, right_answer, steps, kinds):
        id = int(question.split()[-1])
        self.read.append(id)
        self.kinds = list(kinds)
        if id in self.odd:
            return dict(self.odd[id])
        kind, step = self.truth[id]
        for n, text in enumerate(steps, 1):
            if text == f"run {id} step {step}: here":
                return {"kind": kind, "step": n, "quote": f"step {step}: here"}
        return {"kind": MISSED if kind == DATE else DATE, "step": len(steps), "quote": steps[-1]}  # it never saw the place


def week_of(kinds, passed, size=6):
    """Failed runs first, in the order of `kinds`, and then the ones that passed."""
    runs, truth = [], {}
    for id, kind in enumerate(kinds):
        step = {MISSED: 1, IGNORED: 3, DATE: 5}[kind]
        steps = [f"run {id} step {n}: {'here' if n == step else 'fine'}" for n in range(1, size + 1)]
        runs.append({"id": id, "question": f"question {id}", "right_answer": "42", "steps": steps, "passed": False})
        truth[id] = (kind, step)
    for id in range(len(kinds), len(kinds) + passed):
        runs.append({"id": id, "question": f"question {id}", "right_answer": "42", "steps": ["fine"], "passed": True})
    return runs, truth


runs, truth = week_of([MISSED] * 2 + [IGNORED] * 5 + [DATE], passed=12)
model = Model(truth)
report = weekly_report(runs, model, week=7)
check("eight failures: what broke first", dict(report["counts"]), {MISSED: 2, IGNORED: 5, DATE: 1})
check("each of them was read once", sorted(model.read), list(range(8)))
check("the model may say that it's something else", sorted(model.kinds), sorted([MISSED, IGNORED, DATE, "something else"]))
check("the most that each could be worth", {k: round(n, 1) for k, n in report["at_most"].items()}, {MISSED: 10.0, IGNORED: 25.0, DATE: 5.0})
check("and no promises", "gain" in report, False)
check("every verdict was sound, so people get", report["for_people"], [])

odd = {
    0: {"kind": "answered about another supplier", "step": 1, "quote": "here"},
    1: {"kind": "something else", "step": 1, "quote": "here"},
    2: {"kind": IGNORED, "step": 3, "quote": "words that aren't there"},
    3: {"kind": IGNORED, "step": 2, "quote": "step 3: here"},
    4: {"kind": IGNORED, "step": 0, "quote": "step 6: fine"},
    5: {"kind": IGNORED, "step": 9, "quote": "step 3: here"},
    6: {"kind": IGNORED, "step": 3, "quote": ""},
}
report = weekly_report(runs, Model(truth, odd), week=7)
check("seven odd verdicts: people get", sorted(report["for_people"]), [0, 1, 2, 3, 4, 5, 6])
check("and only the sound one is counted", {k: n for k, n in report["counts"].items() if n}, {DATE: 1})

runs, truth = week_of([DATE] * 100 + [IGNORED] * 200, passed=700)  # the file happens to be sorted
model = Model(truth)
report = weekly_report(runs, model, week=7)
check("300 failures: it reads 100 different ones", (len(model.read), len(set(model.read))), (100, 100))
check("and not the first 100, so 'ignored the page' comes out on top", report["counts"][IGNORED] > report["counts"][DATE], True)
check("the points add up to the 30 that are missing", round(sum(report["at_most"].values()), 1), 30.0)
again, other = Model(truth), Model(truth)
weekly_report(runs, again, week=7)
weekly_report(runs, other, week=8)
check("week 7 again gives the same runs", sorted(again.read) == sorted(model.read), True)
check("week 8 gives others", sorted(other.read) == sorted(model.read), False)
