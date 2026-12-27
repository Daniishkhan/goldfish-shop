# Exercise 44.1: When to hedge
#
# 100 requests arrive with primary TTFT latencies (`80` take `300ms`, `15` take `600ms`,
# `5` take `3,000ms`). Every hedged request fires a second call costing `1` unit if
# `primary_ms > HEDGE_AT_MS`. Set `HEDGE_AT_MS` to the smallest multiple of `200`
# milliseconds that cuts tail waits to under `1,000ms` while paying for at most `10` extra
# calls across the 100 requests.

HEDGE_AT_MS = 200  # <- change this number

latencies = [300] * 80 + [600] * 15 + [3_000] * 5
extra_calls = sum(1 for ms in latencies if ms > HEDGE_AT_MS)
worst_ms = max(min(ms, HEDGE_AT_MS + 300) for ms in latencies)
print(f"hedge at {HEDGE_AT_MS}ms: extra_calls={extra_calls}, worst_wait={worst_ms}ms")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("multiple of 200", HEDGE_AT_MS % 200, 0)
check("at most 10 extra calls", extra_calls <= 10, True)
check("worst wait under 1,000ms", worst_ms < 1_000, True)
check("smallest multiple of 200", HEDGE_AT_MS == 200 or sum(1 for ms in latencies if ms > HEDGE_AT_MS - 200) > 10, True)
