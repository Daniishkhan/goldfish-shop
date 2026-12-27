# Exercise 3.5: Is the new model better? (about 30 minutes)
#
# Before the switch, a person has to say yes. Write the report that they'd need.
#
# `questions` is a dict from a question to the id of the page that answers it, or `None`
# if no page does. `old` and `new` are dicts from each question to the list of ids that
# the search returned with that model, best first. `never_break` is a set of questions
# that have to go on working.
#
# `compare(questions, old, new, never_break, k)` returns a dict with these keys. A
# question with a page is found if its page is in the first `k` results. A question
# without one is quiet if the search returned nothing at all.
#
# - `found_old` and `found_new`: how many were found
# - `fixed`: a sorted list of the questions that only the new model found
# - `broke`: a sorted list of the questions that only the old one found
# - `quiet_old` and `quiet_new`: how many were quiet
# - `switch`: `True` only if the new model fixed more than it broke, luck is an unlikely
#   reason for it, it broke nothing in `never_break`, and it's quiet at least as often as
#   the old one
#
# For the luck there's a helper below the line. `by_luck(fixed, broke)` takes two counts,
# and says how often two equally good models would give a split at least that uneven.
# Below 0.05 counts as unlikely.
#
# If a question is missing from `old` or `new`, it was never run. Raise a `ValueError`
# with the question in its message. Don't count it as "not found".


def compare(questions, old, new, never_break, k):
    for results in (old, new):
        for question in questions:
            if question not in results:
                raise ValueError(f"never asked: {question}")

    def found(results):
        return {q for q, page in questions.items()
                if page is not None and page in results[q][:k]}

    def quiet(results):
        return sum(1 for q, page in questions.items()
                   if page is None and not results[q])

    before, after = found(old), found(new)
    fixed, broke = after - before, before - after
    return {
        "found_old": len(before),
        "found_new": len(after),
        "fixed": sorted(fixed),
        "broke": sorted(broke),
        "quiet_old": quiet(old),
        "quiet_new": quiet(new),
        "switch": len(fixed) > len(broke)
        and by_luck(len(fixed), len(broke)) < 0.05
        and not broke & set(never_break)
        and quiet(new) >= quiet(old),
    }


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import math


def by_luck(fixed, broke):
    """The chance that a coin tossed fixed + broke times is at least this uneven."""
    n, most = fixed + broke, max(fixed, broke)
    return min(1, 2 * sum(math.comb(n, k) for k in range(most, n + 1)) / 2**n)


questions = {"stolen card": 7, "money back": 0, "opening hours": 3, "charged twice": 9, "reset password": 5, "insure pets": None, "are you hiring": None}
old = {"stolen card": [7, 1], "money back": [4, 2, 8], "opening hours": [3], "charged twice": [1, 2, 9], "reset password": [8, 5], "insure pets": [], "are you hiring": [3]}
new = {"stolen card": [1, 7], "money back": [0, 4], "opening hours": [8, 1], "charged twice": [9], "reset password": [5], "insure pets": [], "are you hiring": []}

report = compare(questions, old, new, set(), 2)
check("the keys", sorted(report), ["broke", "fixed", "found_new", "found_old", "quiet_new", "quiet_old", "switch"])
check("found with the old one", report["found_old"], 3)
check("found with the new one", report["found_new"], 4)
check("fixed", report["fixed"], ["charged twice", "money back"])
check("broke", report["broke"], ["opening hours"])
check("quiet, old and new", (report["quiet_old"], report["quiet_new"]), (1, 2))
one = compare(questions, old, new, set(), 1)
check("with k = 1, found", (one["found_old"], one["found_new"]), (2, 3))
check("with k = 1, fixed", one["fixed"], ["charged twice", "money back", "reset password"])
check("with k = 1, broke", one["broke"], ["opening hours", "stolen card"])
check("nothing found for a question that has a page isn't quiet", compare(questions, old, {**new, "money back": []}, set(), 2)["quiet_new"], 2)


def switch(fixed, broke, never_break=(), quiet=(3, 3)):
    """A hundred questions with a page, and five without. Would you switch?"""
    page = {f"question {n}": n for n in range(100)}
    before = {q: [] if n < fixed or n >= 95 else [n] for q, n in page.items()}
    after = {q: [] if fixed <= n < fixed + broke or n >= 95 else [n] for q, n in page.items()}
    for n in range(5):
        page[f"no page {n}"] = None
        before[f"no page {n}"] = [] if n < quiet[0] else [1]
        after[f"no page {n}"] = [] if n < quiet[1] else [1]
    return compare(page, before, after, set(never_break), 10)["switch"]


check("it fixed 12 and broke 2. Switch?", switch(12, 2), True)
check("it fixed 9 and broke 6", switch(9, 6), False)
check("it fixed 2 and broke 12", switch(2, 12), False)
check("it fixed 6 and broke none", switch(6, 0), True)
check("it fixed 5 and broke none, which can be luck", switch(5, 0), False)
check("it changed nothing", switch(0, 0), False)
check("it fixed 30 and broke 1, and that one must never break", switch(30, 1, {"question 30"}), False)
check("one that must never break didn't", switch(12, 2, {"question 50", "question 3"}), True)
check("one that must never break was never found by either", switch(12, 2, {"question 99"}), True)
check("it's quiet less often than the old one", switch(12, 2, quiet=(3, 2)), False)
check("it's quiet more often", switch(12, 2, quiet=(3, 5)), True)

for name, a, b in (("old", {q: r for q, r in old.items() if q != "money back"}, new), ("new", old, {q: r for q, r in new.items() if q != "are you hiring"})):
    left_out = "money back" if name == "old" else "are you hiring"
    try:
        said = compare(questions, a, b, set(), 2)
    except ValueError as error:
        said = left_out in str(error)
    except KeyError:
        said = "a KeyError"
    check(f"a question that was never asked of the {name} model is an error that names it", said, True)
