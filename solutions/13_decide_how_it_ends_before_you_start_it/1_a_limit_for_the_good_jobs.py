# Exercise 13.1: A limit for the good jobs (about 5 minutes)
#
# These are last month's good jobs: 380 of them, and how many steps each took, at 5 cents
# a step. A colleague saw that the average was 12 steps, and set the limit to 60 cents. A
# job that would go over the limit is cut off. The 20 hopeless jobs of a night use all of
# whatever you allow.
#
# Set `LIMIT` so that at most 1 good job in 100 is cut off, and the 20 hopeless ones cost
# no more than $45 a night together.

LIMIT = 200  # cents  <- change this number

# steps: how many of the good jobs took that many
GOOD = {5: 57, 8: 98, 11: 97, 14: 51,
        18: 42, 24: 25, 33: 8, 45: 2}

jobs = sum(GOOD.values())
average = sum(steps * n for steps, n in GOOD.items()) / jobs
cut = sum(n for steps, n in GOOD.items() if steps * 5 > LIMIT)

print(f"{jobs} good jobs, {average:.0f} steps on average")
print(f"cut off: {cut}, which is {cut / jobs:.1%}")
print(f"20 hopeless jobs: ${20 * LIMIT / 100:.2f} a night")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("at most 1 good job in 100 is cut off", cut / jobs <= 0.01, True)
check("the hopeless ones cost $45 or less", 20 * LIMIT <= 4500, True)
