# Exercise 37.1: When to close the book (about 5 minutes)
#
# An agent makes 600 model calls in one job. Each call is given the whole conversation,
# and everything that a call is given goes into the job's history. A history starts with a
# summary of 40 KB, and each call makes the conversation 2 KB longer.
#
# Temporal sends a warning when a history passes 10 MB, so stay under that. But each new
# history begins with a summary, and a summary leaves things out, so don't make more than
# eight of the 600-call job's handovers. Set `CALLS` to the number of calls that one
# history gets.

CALLS = 150  # <- change this number


def history_mb(calls: int) -> float:
    """How big one history gets, in megabytes."""
    kb = sum(40 + 2 * call for call in range(1, calls + 1))
    return kb / 1000


def handovers(calls: int, job: int = 600) -> int:
    histories = -(-job // calls)  # rounded up
    return histories - 1


print(f"each history: {history_mb(CALLS):.1f} MB")
print("handovers:", handovers(CALLS))


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("a history stays under 10 MB", history_mb(CALLS) < 10, True)
check("and there are eight handovers at most", 0 <= handovers(CALLS) <= 8, True)
