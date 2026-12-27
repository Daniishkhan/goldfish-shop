# Exercise 24.1: How many drafts? (about 5 minutes)
#
# A letter that's refused `MAX_DRAFTS` times goes to a person. The letters team can take
# 1,100 a month. But every draft is also another chance for a hopeless letter to slip past
# the reviewer, which misses a bad one in ten.
#
# Set `MAX_DRAFTS` so that the team can keep up, and no more than 35% of the hopeless
# letters get approved.

MAX_DRAFTS = 5  # <- change this number

total, hopeless, again, missed = 20_000, 600, 0.38, 0.10


def month(drafts: int) -> tuple[int, float]:
    slipped = 1 - (1 - missed) ** drafts
    fixable = (total - hopeless) * again**drafts
    return round(hopeless * (1 - slipped) + fixable), slipped


for drafts in range(1, 8):
    people, slipped = month(drafts)
    print(f"{drafts} drafts: {people:5,} to a person,",
          f"{slipped:.0%} of the hopeless ones approved")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


people, slipped = month(MAX_DRAFTS)
check("the letters team can take them", people <= 1100, True)
check("hopeless letters that slip through, at most 35%", slipped <= 0.35, True)
