# Exercise 35.1: How long may a case stand still? (about 5 minutes)
#
# The dull fix for a yes that arrives too late is to freeze the case. From the moment that
# a person opens it, the customer's messages wait. If no answer has come after
# `FREEZE_MINUTES`, the case thaws, takes in what was waiting, and has to be read again.
#
# Here's how long ten supervisors took from opening a case to answering it. Set
# `FREEZE_MINUTES` so that at least nine of the ten can finish, and no customer waits
# longer than half an hour.

FREEZE_MINUTES = 10  # <- change this number

took = [4, 7, 26, 9, 12, 13, 190, 15, 18, 22]  # in minutes

finished = [t for t in took if t <= FREEZE_MINUTES]
print(f"{len(finished)} of {len(took)} could finish")
print(f"a customer waits {FREEZE_MINUTES} minutes at most")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("supervisors who can finish, of ten", sum(t <= FREEZE_MINUTES for t in took) >= 9, True)
check("no customer waits longer than half an hour", FREEZE_MINUTES <= 30, True)
