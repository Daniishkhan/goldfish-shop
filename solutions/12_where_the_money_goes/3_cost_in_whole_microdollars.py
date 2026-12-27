# Exercise 12.3: Cost in whole microdollars
#
# Write `cost(usage, prices)`, which returns an integer total in microdollars. `usage` has
# keys `"input"`, `"cache_read"`, `"cache_write"`, and `"output"` (token counts; some keys
# may be omitted). `prices` has the same keys as prices in dollars per million tokens
# (which equals microdollars per token, e.g. `2.0` for `$2/M`, `0.2` for `$0.20/M`).
# Compute the sum and return `round(...)` as an `int`.


def cost(usage: dict, prices: dict) -> int:
    total = 0.0
    for key in ("input", "cache_read", "cache_write", "output"):
        total += usage.get(key, 0) * prices[key]
    return round(total)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


prices = {"input": 2.0, "cache_read": 0.2, "cache_write": 2.5, "output": 10.0}

u1 = {"input": 2_000, "cache_read": 18_000, "cache_write": 0, "output": 300}
# 2000*2 + 18000*0.2 + 300*10 = 4000 + 3600 + 3000 = 10600
check("mixed cached and uncached", cost(u1, prices), 10_600)
check("returns an int", type(cost(u1, prices)), int)

u2 = {"input": 500, "output": 100}  # omitted cache keys
check("handles missing keys", cost(u2, prices), 2_000)
