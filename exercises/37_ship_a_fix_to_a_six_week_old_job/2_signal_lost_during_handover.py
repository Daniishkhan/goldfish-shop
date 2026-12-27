# Exercise 37.2: Signal lost during handover
#
# Before calling `continue_as_new`, this workflow packages its `count` into the handover
# state—forgetting that unread signals are still sitting in `inbox`. Fix the marked line
# so `inbox` is drained into `carry_over` and handed to run #2.


def handover(state: dict, inbox: list[str]) -> dict:
    carry_over = {"count": state["count"], "pending": []}
    # <- bug: inbox signals are ignored and lost when run #1 closes!
    return carry_over


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


inbox = ["set_currency:EUR", "approve:yes"]
next_args = handover({"count": 500}, inbox)
print("next run starts with:", next_args)
check("pending signals carried to run #2", next_args["pending"], ["set_currency:EUR", "approve:yes"])
check("inbox drained before closing run #1", inbox, [])
