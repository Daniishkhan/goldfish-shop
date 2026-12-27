# Exercise 17.1: Where does the breakpoint go? (about 5 minutes)
#
# A model marks 2,000 essays, one in each request. Every request has the five blocks
# below, in this order. `MARK_AFTER` says after how many of them the cache breakpoint
# goes. Everything up to there is written to the cache, and read from there next time if
# it's the same. What comes after it costs the ordinary price.
#
# The breakpoint is at the very end now, and the cache makes the bill bigger. Move it to
# where the bill is smallest.

MARK_AFTER = 3  # <- change this number

blocks = [  # what it is, its tokens, is it new in each request?
    ("how to mark", 400, False),
    ("the rubric", 5_200, False),
    ("ten marked examples", 3_400, False),
    ("the date and time", 10, True),
    ("the essay", 900, True),
]


def cost(mark_after: int, requests: int = 2_000) -> float:
    marked, rest = blocks[:mark_after], blocks[mark_after:]
    size = sum(tokens for _, tokens, _ in marked)
    if any(new for _, _, new in marked):
        cached = requests * size * 2.50   # written every time
    else:
        cached = size * 2.50 + (requests - 1) * size * 0.20
    plain = requests * sum(tokens for _, tokens, _ in rest) * 2
    return (cached + plain) / 1e6


print(f"no marker: ${cost(0):.2f}")
print(f"marker after {MARK_AFTER}: ${cost(MARK_AFTER):.2f}")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("where the marker is", MARK_AFTER in range(6), True)
check("the bill is the smallest there is", cost(MARK_AFTER) == min(cost(n) for n in range(6)), True)
