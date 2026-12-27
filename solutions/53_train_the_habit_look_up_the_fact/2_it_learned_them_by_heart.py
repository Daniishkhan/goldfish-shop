# Exercise 53.2: It learned them by heart (about 10 minutes)
#
# `keep` watches a training run. It gets one row for each time through the examples: which
# round it was, the loss on the examples, and the loss on the ones that were kept back. It
# says which round's adapter to keep, and in which round to stop.
#
# It keeps the round that did best on the examples themselves, and it never stops early.
# So it nearly always keeps the last one, which knows them by heart.
#
# Keep the round with the lowest loss on the examples that were kept back. If two are
# equal, keep the earlier one. Stop as soon as `patience` rounds in a row haven't beaten
# the best so far. Whatever comes after that round never happened. If the run ends first,
# it stopped in its last round.


def keep(rounds, patience=3):
    """Returns (the round to keep, the round where we stop)."""
    best, lowest, since = None, float("inf"), 0
    for number, on_examples, kept_back in rounds:
        if kept_back < lowest:
            best, lowest, since = number, kept_back, 0
        else:
            since += 1
        if since == patience:
            break
    return best, number


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


supplier = [(1, 1.10, 1.14), (2, 0.84, 0.97), (3, 0.66, 0.93), (4, 0.49, 0.98), (5, 0.36, 1.09), (6, 0.27, 1.21), (7, 0.20, 1.30)]
check("the supplier's run: keep the third, and stop after three that are no better", keep(supplier), (3, 6))
bumpy = [(1, 1.10, 1.14), (2, 0.90, 1.00), (3, 0.80, 1.05), (4, 0.70, 1.02), (5, 0.60, 0.95), (6, 0.50, 0.99), (7, 0.40, 1.01), (8, 0.35, 1.00), (9, 0.30, 0.10)]
check("two bad rounds and then a better one", keep(bumpy), (5, 8))
check("with less patience", keep(bumpy, patience=2), (2, 4))
check("the run ends while it's still getting better", keep(supplier[:3]), (3, 3))
check("the run ends before patience does", keep(supplier[:5]), (3, 5))
level = [(1, 1.0, 0.9), (2, 0.9, 0.8), (3, 0.8, 0.8), (4, 0.7, 0.8), (5, 0.6, 0.8), (6, 0.5, 0.7)]
check("equal isn't better", keep(level), (2, 5))
check("rounds that don't start at 1", keep([(10, 0.9, 0.5), (20, 0.8, 0.6), (30, 0.7, 0.7)], patience=2), (10, 30))
