# Exercise 10.5: Monday, as it really was (about 25 minutes)
#
# On Tuesday, the dashboard said "95% of the tool calls succeeded". Write the report that
# would have told the truth. It's made from three places that don't know about each other:
# what the model asked for and what our code answered, what's in the calendar, and what
# the letters say.
#
# `jobs` is a list, with one dict for each claim: `{"claim": 8813, "calls":
# [("book_visit", "failed"), ("open_days", "ok")], "visits": ["Tuesday"], "letter": []}`
#
# `calls` are the tools that the model asked for, with what our code said: `"ok"` or
# `"failed"`. `visits` are the days in the calendar. `letter` has the days that the letter
# names, in any order, and it's empty if the letter says that nothing was booked.
#
# `monday(jobs)` returns a dict:
#
# - `ok`: the share of all calls that were `"ok"`, rounded to 3 places. It's `None` if
#   there were no calls.
# - `not_failed`: how many `book_visit` calls we called `"failed"` though the visit is
#   in the calendar. For each claim, take the visits, subtract the `book_visit` calls that
#   were `"ok"`, and never count more than were called `"failed"`, or fewer than none.
# - `asked_twice`: the claims with more than one `book_visit` call
# - `wasted`: what the extra visits cost. A claim needs one at most, and each costs
#   `PRICE`.
# - `wrong_letter`: the claims where the letter doesn't name exactly the days in the
#   calendar
# - `made_up`: the claims where the letter names a day, and `book_visit` was never
#   called
#
# The three lists are sorted by claim number.

PRICE = 150


def monday(jobs: list[dict]) -> dict:
    said = [a for job in jobs for _, a in job["calls"]]
    ok = None
    if said:
        ok = round(said.count("ok") / len(said), 3)
    not_failed = wasted = 0
    asked_twice, wrong_letter, made_up = [], [], []
    for job in sorted(jobs, key=lambda job: job["claim"]):
        claim, visits = job["claim"], job["visits"]
        booked = [a for tool, a in job["calls"]
                  if tool == "book_visit"]
        unseen = max(0, len(visits) - booked.count("ok"))
        not_failed += min(unseen, booked.count("failed"))
        wasted += PRICE * max(0, len(visits) - 1)
        if len(booked) > 1:
            asked_twice.append(claim)
        if sorted(job["letter"]) != sorted(visits):
            wrong_letter.append(claim)
        if job["letter"] and not booked:
            made_up.append(claim)
    return {
        "ok": ok,
        "not_failed": not_failed,
        "asked_twice": asked_twice,
        "wasted": wasted,
        "wrong_letter": wrong_letter,
        "made_up": made_up,
    }


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def job(claim, booking, visits, letter, lookups=("ok",)):
    """`booking` is what our code said to each book_visit call."""
    return {"claim": claim, "calls": [("find_claim", a) for a in lookups] + [("book_visit", a) for a in booking], "visits": visits, "letter": letter}


def look(jobs, *keys):
    got = monday(jobs)
    return {key: got.get(key, "missing") for key in keys}


# The Monday of this chapter: 2,000 claims with six calls each, and 200 of them with three surveyors
WEEK = ["Tuesday", "Wednesday", "Thursday"]
storm = [job(c, ["failed"] * 3, WEEK, [], ["ok"] * 3) for c in range(2000, 1800, -1)]
storm += [job(c, ["ok"], ["Friday"], ["Friday"], ["ok"] * 5) for c in range(1, 1801)]
check("what the dashboard said", look(storm, "ok"), {"ok": 0.95})
check("failures that weren't", look(storm, "not_failed"), {"not_failed": 600})
check("what it cost", look(storm, "wasted"), {"wasted": 60_000})
check("the claims that asked twice", look(storm, "asked_twice"), {"asked_twice": list(range(1801, 2001))})
check("the letters that are wrong", look(storm, "wrong_letter"), {"wrong_letter": list(range(1801, 2001))})
check("days that are made up", look(storm, "made_up"), {"made_up": []})

# An ordinary day, with a bit of everything
day = [
    job(40, ["failed"], [], []),  # it really did fail
    job(39, ["failed", "ok"], ["Monday"], ["Monday"]),  # it failed, and then it worked
    job(38, ["failed", "ok"], ["Monday", "Friday"], ["Friday"]),  # both worked, and the letter knows about one
    job(37, [], [], ["Tuesday"], ["ok", "failed"]),  # it never booked, and says that it did
    job(36, ["ok", "ok"], ["Friday", "Monday"], ["Monday", "Friday"]),
    job(35, ["ok"], ["Monday"], ["Tuesday"]),
    job(34, [], [], [], []),
    job(33, [], ["Thursday"], ["Thursday"]),  # a person booked this one
    job(32, ["ok"], [], ["Monday"]),  # we said "ok", and there's no visit
]
check("the share that's ok", look(day, "ok"), {"ok": 0.778})
check("only 38 has a failure that wasn't one", look(day, "not_failed"), {"not_failed": 1})
check("a lookup that's repeated isn't a change that's repeated", look(day, "asked_twice"), {"asked_twice": [36, 38, 39]})
check("two claims have a visit too many", look(day, "wasted"), {"wasted": 300})
check("the wrong letters", look(day, "wrong_letter"), {"wrong_letter": [32, 35, 37, 38]})
check("a day, and no call that could have booked it", look(day, "made_up"), {"made_up": [33, 37]})
check("the same day twice is two visits", look([job(1, ["failed", "ok"], ["Monday", "Monday"], ["Monday"])], "wasted", "wrong_letter"), {"wasted": 150, "wrong_letter": [1]})
check("a claim with no calls at all", look([job(1, [], [], [], [])], "ok", "wasted", "wrong_letter"), {"ok": None, "wasted": 0, "wrong_letter": []})
