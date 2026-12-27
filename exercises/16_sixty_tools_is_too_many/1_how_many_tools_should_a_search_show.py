# Exercise 16.1: How many tools should a search show? (about 5 minutes)
#
# Twenty searches were taken from last week's log, and a person wrote down which tool each
# of them needed. `places` says how far down the results that tool was: 1 is the top, and
# 0 means that it wasn't found at all.
#
# Each tool that a search shows adds its description to the request, at 350 tokens. Set
# `SHOW` so that at least 85% of the searches show the right tool, and one search adds no
# more than 2,000 tokens.

SHOW = 1  # <- change this number

places = [1, 1, 3, 1, 2, 1, 1, 4, 1, 2,
          0, 1, 3, 1, 9, 1, 2, 7, 1, 4]


def shown(limit: int) -> float:
    return sum(1 <= p <= limit for p in places) / len(places)


for limit in (1, 2, 3, 5, 10, 60):
    print(f"show {limit}: {shown(limit):.0%} have the right one,",
          f"{limit * 350:,} tokens a search")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("at least 85% of the searches show the right tool", shown(SHOW) >= 0.85, True)
check("a search adds no more than 2,000 tokens", 1 <= SHOW and SHOW * 350 <= 2000, True)
