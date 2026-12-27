# Exercise 53.1: How many numbers in LoRA
#
# A 4,096 by 4,096 layer has 16.8 million weights. You want a LoRA adapter that uses less
# than 1% as many numbers while keeping the highest rank among powers of two (`4`, `8`,
# `16`, `32`, `64`). Change `RANK` to find it.

D = 4096
RANK = 64  # <- change this number

base = D * D
adapter = 2 * D * RANK
share = adapter / base
print(f"rank {RANK}: {adapter:,} weights ({share:.2%} of base)")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("power of two", RANK in (4, 8, 16, 32, 64), True)
check("under 1% of base weights", share < 0.01, True)
twice = (2 * D * (RANK * 2)) / base
check("double the rank would break 1%", twice >= 0.01, True)
