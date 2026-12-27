# Exercise 59.3: Token bucket rate limiter
#
# Write `TokenBucket(capacity, refill_per_sec)` with `allow(now, cost=1.0) -> bool`. Start
# full (`tokens = capacity`, `last = 0.0`). On each `allow(now, cost)`: - Refill `max(0.0,
# now - last) * refill_per_sec`, capped at `capacity`. - Update `last = max(last, now)` so
# out-of-order timestamps never move the clock backwards. - If `tokens >= cost`, subtract
# `cost` and return `True`; otherwise leave `tokens` unchanged and return `False`.


class TokenBucket:
    def __init__(self, capacity: float, refill_per_sec: float):
        self.capacity = float(capacity)
        self.refill_per_sec = float(refill_per_sec)
        self.tokens = float(capacity)
        self.last = 0.0

    def allow(self, now: float, cost: float = 1.0) -> bool:
        if now > self.last:
            self.tokens = min(self.capacity, self.tokens + (now - self.last) * self.refill_per_sec)
            self.last = now
        if self.tokens >= cost:
            self.tokens -= cost
            return True
        return False


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


b = TokenBucket(capacity=3, refill_per_sec=2)
check("first 3 allowed at t=0", [b.allow(0.0) for _ in range(3)], [True, True, True])
check("4th blocked at t=0", b.allow(0.0), False)
check("after 0.5s, 1 token refilled", b.allow(0.5), True)
check("2nd at t=0.5 blocked", b.allow(0.5), False)
check("out-of-order t=0.2 doesn't crash or drain", b.allow(0.2), False)
check("at t=10.0 capped at capacity 3", [b.allow(10.0, cost=2.0), b.allow(10.0, cost=1.0), b.allow(10.0)], [True, True, False])
