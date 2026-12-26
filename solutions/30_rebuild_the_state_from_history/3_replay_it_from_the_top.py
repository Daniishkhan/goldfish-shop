# Exercise 30.3: Replay it from the top
#
# This workflow is a generator. At each `yield` it asks for something, and stops until
# it's sent the result. Write `replay(workflow, history)`. Start the workflow, and send it
# the results in the history, one by one. Give back `("asks", what)` with the first thing
# that has no result yet, or `("finished", result)` if it gets to the end.


def refund_job():
    amount = yield "how much?"
    refund = yield f"send {amount}"
    return f"{refund}, for {amount}"


def replay(workflow, history: list[str]) -> tuple[str, str]:
    job = workflow()
    try:
        what = next(job)
        for result in history:
            what = job.send(result)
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


check("no history", replay(refund_job, []), ("asks", "how much?"))

history = ["$40"]
check("one result", replay(refund_job, history), ("asks", "send $40"))
check("and again", replay(refund_job, history), ("asks", "send $40"))

history.append("re_1")
check("all of them", replay(refund_job, history), ("finished", "re_1, for $40"))
