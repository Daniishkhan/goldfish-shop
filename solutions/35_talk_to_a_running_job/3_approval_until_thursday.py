# Exercise 35.3: Approval until Thursday
#
# Write `resolve_approval(events, deadline)`. Each item in `events` is `(time, kind,
# value)`: - `("signal", "yes")` or `("signal", "no")` - `("timer", "deadline")` Return
# `"approved"` if `"yes"` arrives before or at `deadline`, `"rejected"` if `"no"` arrives
# first, or `"timed_out"` if the `"timer"` fires at `deadline` with no decision yet. Once
# a decision is made, ignore any later signals or timers.


def resolve_approval(events: list[tuple[int, str, str]], deadline: int) -> str:
    decision = None
    for time, kind, value in sorted(events, key=lambda e: e[0]):
        if decision is not None:
            break
        if kind == "signal" and value in ("yes", "no") and time <= deadline:
            decision = "approved" if value == "yes" else "rejected"
        elif kind == "timer" and time >= deadline:
            decision = "timed_out"
    return decision or "timed_out"


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("approved in time", resolve_approval([(10, "signal", "yes"), (100, "timer", "deadline")], 100), "approved")
check("signal right at deadline before timer wins", resolve_approval([(100, "signal", "yes"), (100, "timer", "deadline")], 100), "approved")
check("timer at deadline before same-tick signal times out", resolve_approval([(100, "timer", "deadline"), (100, "signal", "yes")], 100), "timed_out")
check("rejected first, late yes ignored", resolve_approval([(20, "signal", "no"), (30, "signal", "yes")], 100), "rejected")
check("late yes after deadline loses to timer", resolve_approval([(100, "timer", "deadline"), (120, "signal", "yes")], 100), "timed_out")
check("two approvals, first wins", resolve_approval([(15, "signal", "yes"), (16, "signal", "no")], 100), "approved")
check("empty events times out", resolve_approval([], 100), "timed_out")
