# Exercise 50.2: The first mistake
#
# Each transcript lists `(step, ok, note)`. Downstream steps often fail because an earlier
# step went wrong. Fill in `first_mistakes` with the `step` name where each transcript
# first broke.

transcripts = {
    "t1": [
        ("retrieve", True, "found contract"),
        ("reason", False, "ignored annual exclusion"),
        ("reply", False, "promised invalid refund"),
    ],
    "t2": [
        ("retrieve", False, "returned unrelated FAQ"),
        ("reason", False, "guessed policy from memory"),
        ("reply", False, "quoted wrong window"),
    ],
    "t3": [
        ("retrieve", True, "found order"),
        ("tool", False, "passed date as 'soon'"),
        ("reply", False, "apologised for server error"),
    ],
}

first_mistakes = {
    "t1": "reason",  # <- fill in the first broken step
    "t2": "retrieve",  # <- fill in the first broken step
    "t3": "tool",  # <- fill in the first broken step
}


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


valid = {"retrieve", "reason", "tool", "reply"}
check("all keys present", set(first_mistakes) == set(transcripts), True)
check("all values are valid steps", set(first_mistakes.values()) <= valid, True)
check("t1 first break", first_mistakes["t1"], "reason")
check("t2 first break", first_mistakes["t2"], "retrieve")
check("t3 first break", first_mistakes["t3"], "tool")
