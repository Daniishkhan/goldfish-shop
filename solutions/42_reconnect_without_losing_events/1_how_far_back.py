# Exercise 42.1: How far back? (about 5 minutes)
#
# A run lasts for days, and its helpers save 24 events a minute. The table keeps the
# newest `KEEP` events of each run and deletes the older ones. A page that comes back gets
# the events that it missed, if they're all still there. If not, it gets the state of the
# run, and the list of what happened in between is gone.
#
# Set `KEEP` so that the tunnel and the lunch break get their events. Keep at most 2,000,
# because the table is on an expensive disk.

KEEP = 1200  # <- change this number

EVENTS_A_MINUTE = 24
away = {"a tunnel": 4, "lunch": 45, "the night": 9 * 60}

got = {}
for name, minutes in away.items():
    missed = minutes * EVENTS_A_MINUTE
    got[name] = "events" if missed <= KEEP else "state"
    print(f"{name}: missed {missed:,}, gets the {got[name]}")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("after a tunnel, the page gets", got["a tunnel"], "events")
check("after lunch, it gets", got["lunch"], "events")
check("the table keeps 2,000 at most", KEEP <= 2000, True)
check("after a night, it gets", got["the night"], "state")
