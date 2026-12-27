# Exercise 57.2: Cross-tenant leak
#
# This document search function filters by `tenant_id` after slicing `top_k`, and it still
# lets a query return another tenant's documents if the caller omits `tenant_id`. Fix
# `search_contracts` so `tenant_id` is required (raises `ValueError` if empty) and is
# checked before ranking and slicing.


def search_contracts(chunks: list[dict], tenant_id: str, top_k: int = 2) -> list[dict]:
    if not tenant_id:
        raise ValueError("tenant_id is required")
    allowed = [c for c in chunks if c["tenant"] == tenant_id]
    return sorted(allowed, key=lambda c: c["score"], reverse=True)[:top_k]


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


docs = [
    {"id": "a1", "tenant": "acme", "score": 0.99},
    {"id": "a2", "tenant": "acme", "score": 0.91},
    {"id": "b1", "tenant": "beta", "score": 0.85},
    {"id": "b2", "tenant": "beta", "score": 0.72},
]
check("beta gets its own top 2", [d["id"] for d in search_contracts(docs, "beta", 2)], ["b1", "b2"])
failed = False
try:
    search_contracts(docs, "")
except ValueError:
    failed = True
check("empty tenant_id refused", failed, True)
