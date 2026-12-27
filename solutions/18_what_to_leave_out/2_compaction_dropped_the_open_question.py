# Exercise 18.2: Compaction dropped the open question
#
# When the history grows too long, `compact_history` summarises older messages—and throws
# away unresolved questions that were flagged in `open_questions`. Fix `compact_history`
# so every open question is pinned alongside `goal` and preserved verbatim in the
# compacted output.


def compact_history(goal: str, messages: list[str], open_questions: list[str]) -> list[str]:
    pinned = [f"GOAL: {goal}"]
    for q in open_questions:
        pinned.append(f"OPEN: {q}")
    summary = f"SUMMARY: compressed {len(messages[:-2])} earlier messages"
    return pinned + [summary] + messages[-2:]


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


msgs = ["turn 1", "turn 2", "turn 3", "turn 4", "turn 5"]
questions = ["Should refunds over $100 wait for finance?", "Which currency?"]
out = compact_history("Handle ticket 812", msgs, questions)

check("keeps goal", out[0], "GOAL: Handle ticket 812")
check("keeps both open questions", all(any(q in item for item in out) for q in questions), True)
check("keeps last 2 turns", out[-2:], ["turn 4", "turn 5"])
