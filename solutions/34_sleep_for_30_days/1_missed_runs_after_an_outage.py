# Exercise 34.1: Missed runs after an outage
#
# A nightly summary schedule missed 5 runs during a 5-hour outage. Right now `CATCHUP_RUNS
# = 5` floods the database when workers recover. Change that one line so at most 1
# catch-up run fires after an outage (matching a `buffer_one` policy).

CATCHUP_RUNS = 1  # <- change this number

missed_ticks = ["01:00", "02:00", "03:00", "04:00", "05:00"]


def recover(missed, limit):
    return missed[-limit:] if limit > 0 else []


queued = recover(missed_ticks, CATCHUP_RUNS)
print("catch-up runs:", queued)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("runs one latest catch-up", len(queued), 1)
check("picks the freshest missed tick", queued, ["05:00"])
