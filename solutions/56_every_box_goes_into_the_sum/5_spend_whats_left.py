# Exercise 56.5: Spend what's left (about 45 minutes)
#
# You have the first drawing, a list of fixes, and room for some of them. Build
# `afford(steps, fixes, fits, cost)`, which chooses.
#
# A fix is a dictionary with:
#
# - `name`
# - `adds`: a list of steps that it adds to the design
# - `catches`: how many wrong answers it stops in a day
# - `must`: `True` for a fix that isn't up for discussion, like running each query with
#   the asker's own rights
# - `needs`: the name of another fix that has to be in as well, or `None`
#
# `fits(steps)` tells you whether a design, given as a list of steps, stays within its
# limits. `cost(steps)` gives its price for a year.
#
# Return the names of the fixes to build, in the order in which they're listed. All the
# `must` fixes have to be in. Of all the choices that fit, take the one that catches the
# most. If two catch the same, take the cheaper one. If the design doesn't fit with its
# `must` fixes, or one of those needs something that makes it too big, return `None`: then
# the needs have to change, and that's a talk with a person.
#
# There are never more than ten fixes, so you can afford to try every combination. Leave
# `steps` and `fixes` as they were.

from itertools import product


def allowed(chosen, fixes):
    names = {fix["name"] for fix in chosen}
    if any(f["must"] and f["name"] not in names for f in fixes):
        return False
    return all(f["needs"] is None or f["needs"] in names
               for f in chosen)


def afford(steps, fixes, fits, cost):
    best, best_score = None, None
    for picks in product((False, True), repeat=len(fixes)):
        chosen = [f for f, pick in zip(fixes, picks) if pick]
        if not allowed(chosen, fixes):
            continue
        design = list(steps)
        for fix in chosen:
            design += fix["adds"]
        if not fits(design):
            continue
        catches = sum(fix["catches"] for fix in chosen)
        score = (catches, -cost(design))
        if best is None or score > best_score:
            best = [fix["name"] for fix in chosen]
            best_score = score
    return best


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import copy


def box(calls=0, queries=0, seconds=0):
    return {"calls": calls, "queries": queries, "seconds": seconds}


def fix(name, catches, *adds, must=False, needs=None):
    return {"name": name, "adds": list(adds), "catches": catches, "must": must, "needs": needs}


def total(steps, what):
    return sum(step[what] for step in steps)


def limits(calls, queries, seconds):
    room = {"calls": calls, "queries": queries, "seconds": seconds}
    return lambda steps: all(total(steps, what) <= most for what, most in room.items())


def cost(steps):
    return total(steps, "calls") * 70_000 + total(steps, "queries") * 5_000


def try_it(fixes, fits, steps=None):
    steps = [box(calls=4, queries=1, seconds=24)] if steps is None else steps
    before = copy.deepcopy((steps, fixes))
    got = afford(steps, fixes, fits, cost)
    check("(your function left the lists as they were)", (steps, fixes) == before, True)
    return got if got is None else list(got)


rights = fix("own rights", 0, must=True)
repair = fix("repair", 300, box(calls=0.25, seconds=1))
three = fix("three ways", 500, box(calls=2.75, queries=2, seconds=3))
judge = fix("judge", 200, box(calls=1, seconds=4))
adds_up = fix("parts add up", 150)
ask_back = fix("ask which one", 120, box(seconds=2), needs="three ways")

check("room for all of them", try_it([rights, repair, judge], limits(10, 10, 60)), ["own rights", "repair", "judge"])
check("no room for the judge", try_it([rights, repair, judge], limits(5, 10, 30)), ["own rights", "repair"])
check("it isn't about the order: one big one, or two small ones that catch more", try_it([three, repair, judge, fix("sample", 60, box(calls=0.5))], limits(5.75, 10, 60)), ["repair", "judge", "sample"])
check("the one that catches the most isn't in the best choice", try_it([judge, repair, three], limits(6.9, 2, 60)), ["judge", "repair"])
check("and here it is", try_it([judge, repair, three], limits(7, 3, 60)), ["repair", "three ways"])
check("a fix that costs nothing always goes in", try_it([rights, adds_up, three], limits(4, 1, 24)), ["own rights", "parts add up"])
check("one that needs another can't go in alone", try_it([ask_back, three], limits(4, 1, 60)), [])
check("together they can", try_it([ask_back, three], limits(10, 3, 60)), ["ask which one", "three ways"])
check("it needs one that isn't even on the list", try_it([ask_back, repair], limits(10, 10, 60)), ["repair"])

slow_rights = fix("own rights", 0, box(seconds=5), must=True)
check("a must takes the room that another wanted", try_it([judge, slow_rights], limits(10, 10, 30)), ["own rights"])
check("the must doesn't fit, so the needs have to change", try_it([slow_rights, repair], limits(10, 10, 28)), None)
must_ask = fix("ask which one", 120, box(seconds=2), must=True, needs="three ways")
check("a must brings along what it needs", try_it([must_ask, three, repair], limits(6.8, 3, 60)), ["ask which one", "three ways"])
check("and if there's no room for that, it's None", try_it([must_ask, three, repair], limits(6, 3, 60)), None)

first = fix("dear", 200, box(calls=1))
second = fix("cheap", 200, box(calls=0.5))
check("both catch 200, and there's room for one: the cheaper", try_it([first, second], limits(5, 10, 60)), ["cheap"])
check("the same, listed the other way round", try_it([second, first], limits(5, 10, 60)), ["cheap"])
check("a fix that catches nothing and costs money stays out", try_it([fix("logo", 0, box(calls=0.1)), repair], limits(10, 10, 60)), ["repair"])
check("nothing fits but the first drawing", try_it([three, judge], limits(4, 1, 24)), [])
check("no fixes, and it fits", try_it([], limits(4, 1, 24)), [])
check("no fixes, and it doesn't", try_it([], limits(3, 1, 24)), None)
