# Exercise 14.3: The loop (about 20 minutes)
#
# Write `verify_loop`, the loop that this chapter is about.
#
# - `attempt(note)` asks the model for a piece of work. It returns the work, or `None`
#   if the model says that it can't do this one. The first `note` is `""`.
# - `checks` is a list of functions, from cheap to dear. Each takes the work and returns
#   `None` if it's fine, or a message if it isn't.
#
# Run the checks in order and stop at the first message. Send that message, and nothing
# else, as the next `note`. Stop after `tries` attempts.
#
# Return a dict with three keys:
#
# - `state`: `"passed"`, or `"gave up"` if no attempt passed or the model said that it
#   can't, or `"couldn't check"` if a check raised `CantCheck`. (In that case stop at
#   once. Another attempt won't mend the runner.)
# - `tries`: how many times you called `attempt`
# - `result`: the work if it passed. Otherwise it's a string that says why not: the last
#   message, or `"the model can't do it"`, or the text of the `CantCheck` error.
#
# Any other error that a check raises is a bug in the check. Let it through.


class CantCheck(Exception):
    """The check itself is broken. It says nothing about the work."""


def verify_loop(attempt, checks, tries=3):
    note = ""
    for n in range(1, tries + 1):
        work = attempt(note)
        if work is None:
            why = "the model can't do it"
            return {"state": "gave up", "tries": n, "result": why}
        try:
            for passes in checks:
                message = passes(work)
                if message is not None:
                    break
            else:
                return {"state": "passed", "tries": n, "result": work}
        except CantCheck as error:
            return {"state": "couldn't check", "tries": n,
                    "result": str(error)}
        note = message
    return {"state": "gave up", "tries": tries, "result": note}


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def scripted(*works):
    """A model that follows a script, and writes down the notes it was sent."""
    notes, left = [], list(works)

    def attempt(note):
        notes.append(note)
        if not left:
            raise AssertionError("that's one attempt too many")
        return left.pop(0)

    return attempt, notes


ran = []


def parses(work):
    ran.append("parses")
    return "line 3 doesn't parse" if "?" in work else None


def tests(work):
    ran.append("tests")
    if work == "crash":
        raise CantCheck("the test database is down")
    if work == "bug":
        raise KeyError("a bug in the check")
    return None if "right" in work else f"test_thousands failed on {work!r}"


def loop(*works, checks=(parses, tests), **more):
    ran.clear()
    attempt, notes = scripted(*works)
    return verify_loop(attempt, list(checks), **more), notes


check("right the first time", loop("right"), ({"state": "passed", "tries": 1, "result": "right"}, [""]))
check("both checks ran, the cheap one first", ran, ["parses", "tests"])
got, notes = loop("wr?ng", "wrong", "right at last")
check("right the third time", got, {"state": "passed", "tries": 3, "result": "right at last"})
check("the notes it was sent", notes, ["", "line 3 doesn't parse", "test_thousands failed on 'wrong'"])
check("no tests for work that doesn't parse", ran, ["parses", "parses", "tests", "parses", "tests"])
got, notes = loop("a", "b", "c", "right")
check("never right in three", got, {"state": "gave up", "tries": 3, "result": "test_thousands failed on 'c'"})
check("two tries, if you ask for two", loop("a", "b", "right", tries=2)[0], {"state": "gave up", "tries": 2, "result": "test_thousands failed on 'b'"})
check("five tries, if you ask for five", loop("a", "b", "c", "d", "right", tries=5)[0], {"state": "passed", "tries": 5, "result": "right"})
check("the model says that it can't", loop("a", None, "right")[0], {"state": "gave up", "tries": 2, "result": "the model can't do it"})
check("the checker is down", loop("a", "crash", "right")[0], {"state": "couldn't check", "tries": 2, "result": "the test database is down"})
check("work that's empty is still work", loop("", "right", checks=[lambda work: None if work == "" else "not empty"])[0], {"state": "passed", "tries": 1, "result": ""})
check("a message that's empty is still a failure", loop("a", "b", checks=[lambda work: "" if work == "a" else None])[0], {"state": "passed", "tries": 2, "result": "b"})
try:
    loop("bug", "right")
    got = "it was swallowed"
except KeyError:
    got = "it came through"
check("a bug in a check", got, "it came through")
