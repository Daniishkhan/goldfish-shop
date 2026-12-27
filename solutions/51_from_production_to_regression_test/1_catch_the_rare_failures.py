# Exercise 51.1: Catch the rare failures
#
# Tool-error failures make up only 2% of traffic (20 out of 1,000 runs). Pure random
# sampling of 50 traces rarely catches more than one of them. Raise `ERROR_SLICE` on the
# marked line so at least 15 of the 50 sampled traces come from the rare error bucket
# (using stratified sampling).

ERROR_SLICE = 15  # <- change this number
TOTAL_SAMPLE = 50

error_pool = [f"err-{i}" for i in range(20)]
normal_pool = [f"ok-{i}" for i in range(980)]

sample = error_pool[:ERROR_SLICE] + normal_pool[: TOTAL_SAMPLE - ERROR_SLICE]
print(f"sampled {len(sample)} traces, including {sum(x.startswith('err-') for x in sample)} tool errors")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("sample size stays 50", len(sample), 50)
check("cannot exceed pool of 20 errors", ERROR_SLICE <= len(error_pool), True)
check("at least 15 rare error traces included", sum(x.startswith("err-") for x in sample) >= 15, True)
check("still keeps normal runs to catch silent bugs", sum(x.startswith("ok-") for x in sample) >= 20, True)
