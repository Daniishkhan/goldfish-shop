# Exercise 41.1: Bucket size
#
# The provider allows 60 requests a minute (refilling 1 per second) and 20,000 tokens a
# minute. Your worker sends a burst of `BURST` 4,000-token requests at `t = 0`. Set
# `TOKEN_CAPACITY` to the smallest multiple of 1,000 that lets all 5 requests in the burst
# pass without being refused.

TOKEN_CAPACITY = 12_000  # <- change this number

tokens_left = TOKEN_CAPACITY
accepted = 0
for _ in range(5):
    if tokens_left >= 4_000:
        tokens_left -= 4_000
        accepted += 1
print(f"capacity={TOKEN_CAPACITY:,}, accepted={accepted} of 5")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("multiple of 1,000", TOKEN_CAPACITY % 1_000, 0)
check("all 5 requests accepted", accepted, 5)
check("smallest multiple of 1,000", TOKEN_CAPACITY - 1_000 < 20_000, True)
