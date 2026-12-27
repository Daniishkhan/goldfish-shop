# Exercise 58.1: How long do you hold on? (about 5 minutes)
#
# An agent has asked its developer a question. If it gives up its sandbox at once, a quick
# answer still costs a two-minute start. If it holds on, a slow answer keeps the sandbox
# for hours. So it holds on for a while and then lets go.
#
# These are ten typical waits, in minutes. The company has 200 sandboxes and 800 tickets a
# day. Each ticket needs 60 minutes of real work, with two rounds of tests in it. The
# busiest hour is one and a half times the average.
#
# Set `HOLD_MINUTES` so that every developer who answers within ten minutes finds the
# sandbox still there, and the busiest hour fits into the 200.

HOLD_MINUTES = 10  # <- change this number

waits = [2, 180, 4, 9, 300, 240, 420, 6, 1080, 3]
WORK, TICKETS, DAY = 60, 800, 480  # minutes, a day, minutes


def busiest(hold: int) -> float:
    held = sum(min(wait, hold) for wait in waits) / len(waits)
    return 1.5 * TICKETS * (WORK + held) / DAY


for hold in (0, 60, 1080, HOLD_MINUTES):
    print(f"hold for {hold}: {busiest(hold):.0f} sandboxes")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


quick = [wait for wait in waits if wait <= 10]
kept = [wait for wait in quick if wait <= HOLD_MINUTES]
check("quick answers that find the sandbox", kept, quick)
check("the busiest hour fits into 200", busiest(HOLD_MINUTES) <= 200, True)
