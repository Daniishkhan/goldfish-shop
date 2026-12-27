# Exercise 50.1: How many to read
#
# A subtle locale bug causes 3% of your production failures. Raise `SAMPLE_SIZE` on the
# marked line until your chance of seeing that bug at least once reaches 95% or higher.

SAMPLE_SIZE = 100  # <- change this number
RARE_SHARE = 0.03

chance_seen = 1 - (1 - RARE_SHARE) ** SAMPLE_SIZE
print(f"reading {SAMPLE_SIZE} failures gives a {chance_seen:.1%} chance of seeing a 3% bug")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("positive integer", isinstance(SAMPLE_SIZE, int) and SAMPLE_SIZE > 0, True)
check("at least 95% chance of spotting the 3% bug", chance_seen >= 0.95, True)
check("not reading far more than needed (<= 120)", SAMPLE_SIZE <= 120, True)
