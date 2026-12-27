# Exercise 7.1: Don't cut off the summary
#
# The summary needs 250 tokens, and the limit is set too low so the reply stops with
# `max_tokens`. Raise `MAX_TOKENS` so the reply finishes with `end_turn`, without setting
# an unnecessarily huge limit (keep it at 300 or below).

MAX_TOKENS = 250  # <- change this number
NEEDED = 250


def ask_summary(limit: int) -> dict:
    if limit < NEEDED:
        return {"stop_reason": "max_tokens", "tokens_out": limit, "ship": False}
    return {"stop_reason": "end_turn", "tokens_out": NEEDED, "ship": True}


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


reply = ask_summary(MAX_TOKENS)
print("stop_reason:", reply["stop_reason"], "tokens_out:", reply["tokens_out"])
check("limit is bounded at 300 or below", MAX_TOKENS <= 300, True)
check("finished naturally", reply["stop_reason"], "end_turn")
check("ready to ship", reply["ship"], True)
