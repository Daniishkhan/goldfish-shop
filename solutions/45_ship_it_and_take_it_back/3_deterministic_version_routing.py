# Exercise 45.3: Deterministic version routing
#
# Write `version_for(customer_id, rollout)` where `rollout` is a dict: `{"stable": str,
# "canary": str, "pct": int, "pinned": dict[str, str]}`. 1. If `customer_id` is in
# `rollout["pinned"]`, return that exact pinned version (so VIPs or sleeping runs stay put
# regardless of `pct`). 2. Otherwise, hash `customer_id` deterministically
# (`int(hashlib.sha256(customer_id.encode()).hexdigest()[:8], 16) % 100`) and return
# `rollout["canary"]` if `bucket < rollout["pct"]`, else `rollout["stable"]`.

import hashlib


def version_for(customer_id: str, rollout: dict) -> str:
    if customer_id in rollout["pinned"]:
        return rollout["pinned"][customer_id]
    bucket = int(hashlib.sha256(customer_id.encode()).hexdigest()[:8], 16) % 100
    return rollout["canary"] if bucket < rollout["pct"] else rollout["stable"]


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


rollout = {
    "stable": "v41",
    "canary": "v42",
    "pct": 15,
    "pinned": {"vip-1": "v41", "beta-9": "v42"},
}
check("pinned vip stays on stable", version_for("vip-1", rollout), "v41")
check("pinned beta stays on canary", version_for("beta-9", rollout), "v42")
check("same customer deterministic", version_for("acme", rollout), version_for("acme", rollout))

hits = sum(1 for i in range(1_000) if version_for(f"user-{i}", rollout) == "v42")
print(f"15% rollout matched {hits}/1000")
check("canary share near 15%", 110 <= hits <= 190, True)
