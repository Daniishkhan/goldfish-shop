# Exercise 30.3: Read it from the top
#
# This script is a generator. At each `yield` it asks for something, and stops until
# somebody sends it the answer. Write `replay(workflow, diary)`. Start the script, and
# send it the answers in the diary, one by one. Give back `("asks", what)` with the first
# thing that has no answer yet, or `("finished", result)` if it gets to the end.


def trip():
    town = yield "which town?"
    ticket = yield f"a ticket to {town}"
    return f"{ticket}, for {town}"


def replay(workflow, diary: list[str]) -> tuple[str, str]:
    script = workflow()
    try:
        what = next(script)
        for answer in diary:
            what = script.send(answer)
    except StopIteration as end:
        return ("finished", end.value)
    return ("asks", what)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("an empty diary", replay(trip, []), ("asks", "which town?"))

diary = ["Northquay"]
check("one answer", replay(trip, diary), ("asks", "a ticket to Northquay"))
check("and again", replay(trip, diary), ("asks", "a ticket to Northquay"))

diary.append("ticket 1")
check("all of them", replay(trip, diary), ("finished", "ticket 1, for Northquay"))
