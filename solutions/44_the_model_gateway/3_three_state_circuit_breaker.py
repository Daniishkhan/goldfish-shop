# Exercise 44.3: Three-state circuit breaker
#
# Write `CircuitBreaker(fail_limit, cooldown)`. Starts in `self.state = "closed"` with
# `self.failures = 0`. - `allow(now)`: - if `"closed"`, return `True`. - if `"open"` and
# `now - self.opened_at >= self.cooldown`, switch `self.state = "half-open"` and return
# `True`; otherwise return `False`. - if `"half-open"`, return `False` (one probe is
# already in flight) until `record` runs. - `record(ok, now)`: - if `ok`: set `self.state
# = "closed"` and `self.failures = 0`. - if not `ok`: increment `self.failures`. If
# `self.state == "half-open"` or `self.failures >= self.fail_limit`, set `self.state =
# "open"` and `self.opened_at = now`.


class CircuitBreaker:
    def __init__(self, fail_limit: int = 3, cooldown: int = 30):
        self.fail_limit = fail_limit
        self.cooldown = cooldown
        self.state = "closed"
        self.failures = 0
        self.opened_at = 0

    def allow(self, now: int) -> bool:
        if self.state == "closed":
            return True
        if self.state == "open" and now - self.opened_at >= self.cooldown:
            self.state = "half-open"
            return True
        return False

    def record(self, ok: bool, now: int) -> None:
        if ok:
            self.state = "closed"
            self.failures = 0
        else:
            self.failures += 1
            if self.state == "half-open" or self.failures >= self.fail_limit:
                self.state = "open"
                self.opened_at = now


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


cb = CircuitBreaker(fail_limit=2, cooldown=20)
check("initially closed and allowed", (cb.state, cb.allow(0)), ("closed", True))
cb.record(False, now=1)
check("still closed after 1 fail", (cb.state, cb.allow(2)), ("closed", True))
cb.record(False, now=3)
check("opens at fail_limit", cb.state, "open")
check("blocks during cooldown", cb.allow(10), False)
check("allows single probe after cooldown", cb.allow(23), True)
check("now half-open", cb.state, "half-open")
check("blocks second concurrent probe while half-open", cb.allow(24), False)
cb.record(False, now=25)
check("failed probe re-opens immediately", (cb.state, cb.allow(30)), ("open", False))
check("probe again after second cooldown", cb.allow(45), True)
cb.record(True, now=46)
check("successful probe closes circuit", (cb.state, cb.failures, cb.allow(47)), ("closed", 0, True))
