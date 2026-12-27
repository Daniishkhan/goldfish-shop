# Exercise 37.1: Close the history in time
#
# Each step of a monitoring agent runs 2 activities (16 events total). Right now
# `ROLLOVER_STEPS = 4000` tries to run 64,000 events before calling
# continue-as-new—hitting Temporal's 51,200-event hard stop and 10,240-event warning.
# Change `ROLLOVER_STEPS` so it rolls over safely before the 640-step warning (set it to
# `500`).

ROLLOVER_STEPS = 4000  # <- change this number

events = ROLLOVER_STEPS * 16
print("events before continue-as-new:", events)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("below hard stop (51,200 events)", events < 51_200, True)
check("below warning (10,240 events)", events < 10_240, True)
check("rolls over at 500 steps", ROLLOVER_STEPS, 500)
