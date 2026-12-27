# Exercise 41.2: Shared across workers
#
# The provider allows 100 requests per minute total, and you run 4 workers. Each worker
# creates its own `Limiter(limit=100)`, so together they send 400 requests and hit
# provider `429` errors. Fix `make_limiters` so all 4 workers share a single
# `SharedCounter` or split the global cap evenly without exceeding 100.


def make_limiters(num_workers: int, provider_limit: int) -> list[dict]:
    shared = {"limit": provider_limit, "used": 0}
    return [shared for _ in range(num_workers)]


def allow(limiter: dict) -> bool:
    if limiter["used"] >= limiter["limit"]:
        return False
    limiter["used"] += 1
    return True


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


workers = make_limiters(4, 100)
sent = 0
for i in range(160):
    if allow(workers[i % 4]):
        sent += 1
print(f"total sent across 4 workers: {sent}")
check("never exceeds provider limit", sent, 100)
check("all 4 workers share the limit", workers[0] is workers[1], True)
