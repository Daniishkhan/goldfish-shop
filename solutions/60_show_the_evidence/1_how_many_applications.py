# Exercise 60.1: How many applications
#
# At a `10%` reply rate, `8` applications leave a `43%` chance of zero replies. Change
# `APPLICATIONS` to the smallest integer number of applications that pushes the chance of
# zero replies below `5%`.

APPLICATIONS = 29  # <- change this number

REPLY_RATE = 0.10
zero_replies = (1 - REPLY_RATE) ** APPLICATIONS
print(f"{APPLICATIONS} applications -> {zero_replies:.2%} chance of zero replies")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("integer", isinstance(APPLICATIONS, int) and APPLICATIONS > 0, True)
check("below 5% chance of silence", zero_replies < 0.05, True)
prev = (1 - REPLY_RATE) ** (APPLICATIONS - 1)
check("one fewer would be >= 5%", prev >= 0.05, True)
