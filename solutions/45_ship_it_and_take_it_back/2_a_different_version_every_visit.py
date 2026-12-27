# Exercise 45.2: A different version every visit
#
# This router rolls a random number on every call, so the same customer sees `"v41"` on
# message 1 and `"v42"` on message 2. Replace the random roll with a deterministic hash of
# `customer_id` (`sha256` mod 100) so the same customer always gets the same version for a
# given `canary_pct`.

import hashlib


def route_customer(customer_id: str, canary_pct: int) -> str:
    digest = hashlib.sha256(customer_id.encode()).hexdigest()
    bucket = int(digest[:8], 16) % 100
    return "v42" if bucket < canary_pct else "v41"


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


# Same customer must stay pinned across repeated visits
first_visits = [route_customer("cust-42", 25) for _ in range(10)]
check("same version every visit", len(set(first_visits)), 1)

# Across 1,000 customers at 20%, roughly 200 should land in v42
buckets = [route_customer(f"cust-{i}", 20) for i in range(1_000)]
v42_count = buckets.count("v42")
print(f"v42 count out of 1,000 at 20%: {v42_count}")
check("roughly 20% in canary", 150 <= v42_count <= 250, True)
check("0% puts everyone on v41", all(route_customer(f"c{i}", 0) == "v41" for i in range(50)), True)
check("100% puts everyone on v42", all(route_customer(f"c{i}", 100) == "v42" for i in range(50)), True)
