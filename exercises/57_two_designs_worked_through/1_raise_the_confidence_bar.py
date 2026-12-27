# Exercise 57.1: Raise the confidence bar
#
# A support system gets `5,000` tickets a day. Lowering `MIN_CONFIDENCE` automates more
# tickets, at the cost of more confident wrong answers. Change `MIN_CONFIDENCE` to the
# lowest threshold (among `0.60`, `0.70`, `0.80`, `0.90`, `0.95`) that keeps confident
# wrong answers at or below `20` a day.

MIN_CONFIDENCE = 0.70  # <- change this number

# (min_conf, auto_share, wrong_rate_when_auto)
TIERS = [
    (0.60, 0.85, 0.050),
    (0.70, 0.75, 0.035),
    (0.80, 0.60, 0.020),
    (0.90, 0.40, 0.008),
    (0.95, 0.25, 0.004),
]

QUESTIONS = 5_000
auto_share, wrong_rate = next((a, w) for c, a, w in TIERS if c == MIN_CONFIDENCE)
wrong_per_day = QUESTIONS * auto_share * wrong_rate
print(f"conf >= {MIN_CONFIDENCE:.2f}: {auto_share:.0%} auto -> {wrong_per_day:.0f} wrong answers/day")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("valid threshold", MIN_CONFIDENCE in (0.60, 0.70, 0.80, 0.90, 0.95), True)
check("at most 20 wrong answers a day", wrong_per_day <= 20, True)
lower_tier = [w for c, a, w in TIERS if c < MIN_CONFIDENCE]
if lower_tier:
    prev_c, prev_a, prev_w = [(c, a, w) for c, a, w in TIERS if c < MIN_CONFIDENCE][-1]
    check("next lower threshold would exceed 20", QUESTIONS * prev_a * prev_w > 20, True)
