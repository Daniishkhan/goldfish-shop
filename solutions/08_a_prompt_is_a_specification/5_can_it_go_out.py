# Exercise 8.5: Can it go out? (about 30 minutes)
#
# Write the report that would have stopped the release. `release(old, new, cases, ask)`
# compares two prompts. Each case looks like `{"name": "wrong day", "message": "I booked
# the wrong day.", "right": "no refund"}`, and `ask(prompt, case)` gives you the model's
# answer. It returns a dict:
#
# - `in_prompt`: the names of the cases whose `message` is part of the old prompt or the
#   new one. They aren't a test any more, so leave them out of everything below.
# - `fixed`: the names that the old prompt got wrong and the new one gets right
# - `broke`: the names that the old one got right and the new one gets wrong
# - `by_answer`: for each right answer that turns up in the cases, how many the new
#   prompt gets right, and how many there are, like `{"refund": (3, 5)}`
# - `lazy`: the best score that a program could get by always giving the same answer, as
#   a share, rounded to 2 places. If no cases are left, it's `None`.
# - `ship`: `True` if there are cases left, nothing broke, and `lazy` is at most 0.6.
#   Otherwise `False`.
#
# Names stay in the order of `cases`. Every call costs money, so ask once for each prompt
# and case, and don't ask at all about the cases that you leave out.


def release(old: str, new: str, cases: list[dict], ask) -> dict:
    def leaked(case):
        return case["message"] in old or case["message"] in new

    fair = [case for case in cases if not leaked(case)]
    fixed, broke, by_answer = [], [], {}
    for case in fair:
        right = case["right"]
        was_good = ask(old, case) == right
        is_good = ask(new, case) == right
        if is_good and not was_good:
            fixed.append(case["name"])
        if was_good and not is_good:
            broke.append(case["name"])
        good, total = by_answer.get(right, (0, 0))
        by_answer[right] = (good + is_good, total + 1)

    lazy = None
    if fair:
        most = max(total for _, total in by_answer.values())
        lazy = round(most / len(fair), 2)
    return {
        "in_prompt": [c["name"] for c in cases if leaked(c)],
        "fixed": fixed,
        "broke": broke,
        "by_answer": by_answer,
        "lazy": lazy,
        "ship": bool(fair) and not broke and lazy <= 0.6,
    }


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


class Ask:
    """Gives the answers that are written down for each prompt: those of the first, and of the second."""

    def __init__(self, old, **answers):
        self.old, self.answers, self.calls = old, answers, []

    def __call__(self, prompt, case):
        first = prompt == self.old
        self.calls.append((first, case["name"]))
        return self.answers[case["name"]][0 if first else 1]


def case(name, right, message=None):
    return {"name": name, "message": message or f"the message of {name}", "right": right}


def look(result, *keys):
    return {key: result.get(key, "missing") for key in keys}


NO, YES, PERSON = "no refund", "refund", "person"
OLD, NEW = "Be helpful.", "Basic ticket: no refund.\nExample: I lost my job"

# The airline's release, at a tenth of the size
cases = [case("sad", NO, "I lost my job"), case("wrong day", NO), case("promised", NO), case("strike", NO)]
ask = Ask(OLD, **{"sad": (YES, NO), "wrong day": (YES, NO), "promised": (YES, NO), "strike": (NO, NO)})
got = release(OLD, NEW, cases, ask)
check("the case that's also an example", look(got, "in_prompt"), {"in_prompt": ["sad"]})
check("what it fixed, and what it broke", look(got, "fixed", "broke"), {"fixed": ["wrong day", "promised"], "broke": []})
check("each answer by itself", look(got, "by_answer"), {"by_answer": {NO: (3, 3)}})
check("a program that says no to everything gets", look(got, "lazy"), {"lazy": 1.0})
check("so it doesn't go out", look(got, "ship"), {"ship": False})
check("one call for each prompt and case, and none for the one that's left out", sorted(ask.calls), sorted((first, name) for first in (True, False) for name in ("wrong day", "promised", "strike")))

# Now with both kinds, and the cancelled flights are in there
cases = [case("cancelled", YES), case("wrong day", NO), case("flex", YES), case("promised", NO), case("group", PERSON)]
answers = {"cancelled": (YES, NO), "wrong day": (YES, NO), "flex": (YES, YES), "promised": (NO, NO), "group": (NO, "Hm")}
got = release(OLD, NEW, cases, Ask(OLD, **answers))
check("one fixed and one broken", look(got, "in_prompt", "fixed", "broke"), {"in_prompt": [], "fixed": ["wrong day"], "broke": ["cancelled"]})
check("three kinds of answer", look(got, "by_answer"), {"by_answer": {YES: (1, 2), NO: (2, 2), PERSON: (0, 1)}})
check("it broke something, so it stays here", look(got, "lazy", "ship"), {"lazy": 0.4, "ship": False})

answers["cancelled"] = (YES, YES)
check("the same without the break. It isn't perfect, and it's better", look(release(OLD, NEW, cases, Ask(OLD, **answers)), "fixed", "broke", "ship"), {"fixed": ["wrong day"], "broke": [], "ship": True})
check("three of five is still allowed", look(release(OLD, NEW, cases[:4] + [case("ill", NO)], Ask(OLD, **answers, ill=(NO, NO))), "lazy", "ship"), {"lazy": 0.6, "ship": True})
check("a program that says yes to everything is just as lazy", look(release(OLD, NEW, [cases[0], cases[2], cases[3]], Ask(OLD, **answers)), "lazy", "ship"), {"lazy": 0.67, "ship": False})
check("two of three isn't", look(release(OLD, NEW, cases[1:4], Ask(OLD, **answers)), "lazy", "ship"), {"lazy": 0.67, "ship": False})

# The example was in the old prompt, and has been taken out of the new one
got = release(NEW, OLD, [case("sad", NO, "I lost my job"), case("flex", YES), case("promised", NO)], Ask(NEW, sad=(NO, NO), flex=(NO, YES), promised=(NO, NO)))
check("a case that was in the old prompt doesn't count either", look(got, "in_prompt", "fixed", "by_answer", "lazy", "ship"), {"in_prompt": ["sad"], "fixed": ["flex"], "by_answer": {YES: (1, 1), NO: (1, 1)}, "lazy": 0.5, "ship": True})

got = release(OLD, NEW, [case("sad", NO, "I lost my job")], Ask(OLD, sad=(NO, NO)))
check("every case is in the prompt, so there's no test", got, {"in_prompt": ["sad"], "fixed": [], "broke": [], "by_answer": {}, "lazy": None, "ship": False})
