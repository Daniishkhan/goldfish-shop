# Exercise 53.1: The smallest one that's good enough (about 5 minutes)
#
# The supplier wants an adapter for each of its 200 branches, all of them on one graphics
# card. The model and its working memory leave 4 GB free. The team has tried five ranks,
# and a person has marked 100 quotes from each.
#
# A quote or two in 100 is luck. Set `RANK` to the smallest rank that's within one quote
# of the best, and see that all the adapters fit.

RANK = 16  # <- change this number

BRANCHES = 200
ROOM = 4_000_000_000  # bytes
GOOD = {4: 89, 8: 93, 16: 97, 32: 97, 64: 96}  # in 100


def adapter_bytes(rank: int) -> int:
    thin_pair = 2 * 4096 * rank  # numbers
    return thin_pair * 2 * 32 * 2  # squares, layers, bytes


total = BRANCHES * adapter_bytes(RANK)
print(f"one adapter: {adapter_bytes(RANK) / 1e6:.1f} MB")
print(f"all of them: {total / 1e9:.2f} GB")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("it's a rank that was tried", RANK in GOOD, True)
check("all 200 adapters fit", total <= ROOM, True)
check("it's within one quote of the best", max(GOOD.values()) - GOOD[RANK] <= 1, True)
check("and no smaller rank is", [r for r in GOOD if r < RANK and max(GOOD.values()) - GOOD[r] <= 1], [])
