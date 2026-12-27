# Exercise 51.1: The solar customers that were never read (about 5 minutes)
#
# A power company's assistant had 800 conversations last week that look as if they went
# wrong, in four groups. The team reads the same number from each group, ten minutes
# apiece.
#
# Suppose one conversation in five of some group has the same failure. If you read too
# few, you can easily miss it. Set `READ_FROM_EACH` so that the chance of missing it is at
# most 5% in every group, and the week's reading stays within 14 hours.

READ_FROM_EACH = 16  # <- change this number

groups = {"bills": 560, "outages": 140,
          "moving": 80, "solar": 20}


def chance_of_missing(size: int, read: int) -> float:
    """None of those you read has the failure."""
    failed = size // 5
    chance = 1.0
    for n in range(min(read, size)):
        chance *= max(0, size - failed - n) / (size - n)
    return chance


for name, size in groups.items():
    missed = chance_of_missing(size, READ_FROM_EACH)
    print(f"{name}: you'd miss it {missed:.0%} of the time")
read = sum(min(READ_FROM_EACH, n) for n in groups.values())
hours = read / 6  # six in an hour
print(f"{hours:.0f} hours of reading")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


likely_missed = [name for name, size in groups.items() if chance_of_missing(size, READ_FROM_EACH) > 0.05]
check("groups where you'd miss it more than 5% of the time", likely_missed, [])
check("the week's reading stays within 14 hours", hours <= 14, True)
