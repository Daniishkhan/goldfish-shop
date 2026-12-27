# Exercise 27.1: How long may a question wait? (about 5 minutes)
#
# The wholesaler now puts a hold on the card before it asks: the bank sets the money
# aside, and it's charged after the yes. A hold ends by itself, here after 114 hours. So a
# question has to be closed before that, and a yes that comes later doesn't count.
#
# Set `CLOSE_AFTER` so that every ordinary question still gets its answer, and there are
# at least six hours left to charge the card after the last possible yes.

CLOSE_AFTER = 100  # hours <- change this number

HOLD_ENDS = 114  # hours after the question

answered_after = {
    "asked on a Tuesday": 21,
    "asked on a Friday": 69,
    "asked before a long weekend": 93,
}

for when, hours in answered_after.items():
    kept = hours <= CLOSE_AFTER
    print(f"{when}: answered after {hours} hours,",
          "in time" if kept else "TOO LATE")
print("hours left to charge:", HOLD_ENDS - CLOSE_AFTER)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


late = [when for when, hours in answered_after.items() if hours > CLOSE_AFTER]
check("answers that come too late", late, [])
check("at least six hours are left to charge", HOLD_ENDS - CLOSE_AFTER >= 6, True)
