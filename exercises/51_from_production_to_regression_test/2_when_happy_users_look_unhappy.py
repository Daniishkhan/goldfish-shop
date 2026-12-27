# Exercise 51.2: When happy users look unhappy
#
# This detector flags every short session (`turns == 1`) as a user abandonment failure, so
# customers who got a fast right answer on the first try look like broken runs. Fix
# `is_likely_failure` so a single-turn session counts as a failure only if the user
# escalated to a human or re-asked, not when they left satisfied.


def is_likely_failure(session: dict) -> bool:
    return session["turns"] == 1 or session["reasked"] or session["escalated"]


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


happy_quick = {"turns": 1, "reasked": False, "escalated": False}
silent_reask = {"turns": 3, "reasked": True, "escalated": False}
gave_up_to_human = {"turns": 1, "reasked": False, "escalated": True}
normal_chat = {"turns": 2, "reasked": False, "escalated": False}

check("happy one-turn answer is NOT a failure", is_likely_failure(happy_quick), False)
check("quiet re-ask IS a failure", is_likely_failure(silent_reask), True)
check("escalation IS a failure", is_likely_failure(gave_up_to_human), True)
check("normal chat is NOT a failure", is_likely_failure(normal_chat), False)
