# Exercise 40.1: Worth splitting into helpers
#
# Compare one agent carrying `REPORTS` reports of 10,000 tokens each (no cache) against
# spawning `REPORTS` fresh helpers that each read one report and return a 500-token
# summary, plus 2,000 tokens of fixed system overhead per helper. Set `REPORTS` to the
# smallest integer where helpers use strictly fewer total tokens than one context.

REPORTS = 1  # <- change this number

one_context = sum(10_000 * i for i in range(1, REPORTS + 1))
helpers = REPORTS * (2_000 + 10_000 + 500)
print(f"reports={REPORTS}: one_context={one_context:,}, helpers={helpers:,}")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("positive integer", REPORTS >= 1, True)
check("helpers beat one context", helpers < one_context, True)
prev = REPORTS - 1
prev_one = sum(10_000 * i for i in range(1, prev + 1))
prev_helpers = prev * (2_000 + 10_000 + 500)
check("one fewer report wouldn't beat one context", prev_helpers >= prev_one, True)
