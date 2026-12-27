# Exercise 56.1: How many can you afford to ask twice more? (about 5 minutes)
#
# This is another company, where a query takes seven seconds, and nothing has been signed:
# every question runs a query. The careful way runs two more, to compare the results. The
# warehouse has room for ten queries at once, and you want to keep a fifth of it free,
# because questions don't arrive evenly. So eight is the most.
#
# Set `CAREFUL` to the largest whole percentage of questions that can go the careful way
# on a Monday at nine.

CAREFUL = 100  # per cent of questions  <- change this number

A_DAY = 12_000
BUSIEST_HOUR = 1 / 4  # of the day's questions
QUERY_SECONDS = 7


def queries_at_once(careful: int) -> float:
    a_minute = A_DAY * BUSIEST_HOUR / 60
    queries_each = 1 + 2 * careful / 100
    return a_minute * queries_each * QUERY_SECONDS / 60


print(f"{CAREFUL}% careful:",
      f"{queries_at_once(CAREFUL):.1f} queries at once")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("a whole percentage, from 0 to 100", type(CAREFUL) is int and 0 <= CAREFUL <= 100, True)
check("no more than eight queries at once", queries_at_once(CAREFUL) <= 8, True)
check("one more per cent wouldn't have fitted", queries_at_once(CAREFUL + 1) > 8, True)
