# Exercise 21.5: Better for whom? (about 30 minutes)
#
# A new search is ready, and there's a meeting about whether to switch. Write what you'd
# bring to it.
#
# `ndcg(ids, grades, n)` scores one ranked list, from 0 to 1. `grades` says how useful a
# passage is for this question, from 0 to 3. A passage that isn't in `grades` counts as 0.
# The passage at place `rank` adds `grade / log2(rank + 1)`, down to place `n`. Divide by
# what the best possible order of all the graded passages would get in its first `n`. If
# no passage has a grade above 0, return `None`: there was nothing to find.
#
# `compare(tests, old, new)` gets a list of tests like `{"kind": "code", "question": "…",
# "grades": {428: 3}}`. `old` and `new` are two searches: a question goes in, and a list
# of ids comes out. A search finds a question if a passage with a grade of 3 is in its
# first ten. Leave out the tests where no passage has a 3. It returns a dict with an entry
# for each kind, and each entry has:
#
# - `asked`: how many questions of this kind
# - `old` and `new`: how many each search found
# - `fixed` and `broken`: the questions that only the new one found, and that only the
#   old one found, in the order of the tests
# - `not_marked`: how many passages, in the new search's first ten, have no grade for
#   that question. Add them up over the questions.

import math


def ndcg(ids, grades, n=10):
    def dcg(gained):
        return sum(grade / math.log2(rank + 1)
                   for rank, grade in enumerate(gained[:n], 1))

    ideal = dcg(sorted(grades.values(), reverse=True))
    if ideal == 0:
        return None
    return dcg([grades.get(id, 0) for id in ids]) / ideal


def compare(tests, old, new):
    report = {}
    for test in tests:
        kind, question = test["kind"], test["question"]
        grades = test["grades"]
        right = {id for id in grades if grades[id] == 3}
        if not right:
            continue
        row = report.setdefault(kind, {
            "asked": 0, "old": 0, "new": 0,
            "fixed": [], "broken": [], "not_marked": 0})
        before, after = old(question)[:10], new(question)[:10]
        was = bool(right & {*before})
        now = bool(right & {*after})
        row["asked"] += 1
        row["old"] += was
        row["new"] += now
        if now and not was:
            row["fixed"].append(question)
        if was and not now:
            row["broken"].append(question)
        unknown = [id for id in after if id not in grades]
        row["not_marked"] += len(unknown)
    return report


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def near(x):
    return None if x is None else round(x, 3)


check("the best order", near(ndcg([1, 2, 3], {1: 3, 2: 1, 3: 0})), 1.0)
check("the repair is third, and a warning is first", near(ndcg([2, 9, 1], {1: 3, 2: 1})), 0.689)
check("nothing useful was found", near(ndcg([7, 8, 9], {1: 3})), 0.0)
check("an empty list", near(ndcg([], {1: 3})), 0.0)
check("a useful passage that's missing costs you", near(ndcg([1], {1: 3, 2: 3})), 0.613)
check("only the first n count", near(ndcg([5, 6, 1], {1: 3}, n=2)), 0.0)
check("and only n fit in the best order", near(ndcg([1, 2], {1: 2, 2: 2, 3: 2}, n=2)), 1.0)
check("there was nothing to find", ndcg([1, 2], {1: 0}), None)
check("or nobody graded anything", ndcg([1, 2], {}), None)

tests = [
    {"kind": "how", "question": "swap the engine", "grades": {10: 3, 11: 1}},
    {"kind": "code", "question": "E-4012, door is loud", "grades": {428: 3, 30: 0}},
    {"kind": "how", "question": "grease the cable", "grades": {20: 2, 21: 3, 22: 3}},
    {"kind": "code", "question": "E-7085", "grades": {70: 3}},
    {"kind": "how", "question": "is it haunted", "grades": {50: 1}},
    {"kind": "how", "question": "wipe the screen", "grades": {60: 3}},
    {"kind": "part", "question": "price of K46", "grades": {90: 2}},
]
OLD = {"swap the engine": [1, 2, 11], "E-4012, door is loud": [428, 30], "grease the cable": [20], "E-7085": [1, 70], "is it haunted": [50], "wipe the screen": [1, 2, 3, 4, 5, 6, 7, 8, 9, 60], "price of K46": [90]}
NEW = {"swap the engine": [10, 11, 5], "E-4012, door is loud": [30, 31, 32], "grease the cable": [5, 22, 23], "E-7085": [70], "is it haunted": [50, 1], "wipe the screen": [1, 2, 3, 4, 5, 6, 7, 8, 9, 12, 60], "price of K46": [90]}
got = compare(tests, OLD.get, NEW.get)
check("the kinds that have something to find", sorted(got), ["code", "how"])
how, code = got["how"], got["code"]
check("how-to questions: asked, old, new", (how["asked"], how["old"], how["new"]), (3, 1, 2))
check("questions that the new one fixed", how["fixed"], ["swap the engine", "grease the cable"])
check("and one that it broke, by putting it eleventh", how["broken"], ["wipe the screen"])
check("codes: asked, old, new", (code["asked"], code["old"], code["new"]), (2, 2, 1))
check("the one that a technician will call about", (code["fixed"], code["broken"]), ([], ["E-4012, door is loud"]))
check("passages that nobody has graded", (how["not_marked"], code["not_marked"]), (13, 2))
check("no tests, no report", compare([], OLD.get, NEW.get), {})
