# Exercise 54.1: When to pass a job up
#
# Every ticket has a confidence score from the small model. Any job below `CONFIDENCE_MIN`
# escalates to the big model ($0.02 instead of $0.001). Change `CONFIDENCE_MIN` to the
# highest threshold (in steps of `0.05`) that keeps total cost at or below $30 for this
# 10,000-job batch while reaching at least 94% accuracy.

CONFIDENCE_MIN = 0.95  # <- change this number

# Each bucket: (confidence, count, small_acc, big_acc)
BUCKETS = [
    (0.95, 6000, 0.98, 0.99),
    (0.85, 3000, 0.92, 0.98),
    (0.75, 700, 0.65, 0.95),
    (0.60, 300, 0.40, 0.92),
]

cost, right, total = 0.0, 0.0, 0
for conf, n, small_acc, big_acc in BUCKETS:
    escalate = conf < CONFIDENCE_MIN
    cost += n * (0.001 + (0.02 if escalate else 0.0))
    right += n * (big_acc if escalate else small_acc)
    total += n

acc = right / total
print(f"threshold {CONFIDENCE_MIN:.2f}: ${cost:.2f}, accuracy {acc:.2%}")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("within $30 budget", cost <= 30.0 + 1e-9, True)
check("at least 94% accurate", acc >= 0.94, True)
check("highest valid step of 0.05", round(CONFIDENCE_MIN * 20) == CONFIDENCE_MIN * 20, True)
check("0.85 would blow the budget", CONFIDENCE_MIN < 0.85, True)
