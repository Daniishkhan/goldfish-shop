# Exercise 28.2: Overwriting the original run
#
# This `fork` method overwrites the original checkpoint list at `step` and deletes
# everything after it, destroying the audit trail of what went wrong. Fix `fork` so it
# keeps every existing checkpoint untouched and adds a new checkpoint dict whose
# `"parent_id"` points to the chosen checkpoint.


class HistoryStore:
    def __init__(self):
        self.items = []

    def put(self, thread_id: str, step: int, state: dict, parent_id=None) -> str:
        cid = f"ck_{len(self.items) + 1}"
        self.items.append(
            {"id": cid, "thread_id": thread_id, "step": step, "state": dict(state), "parent_id": parent_id}
        )
        return cid

    def fork(self, thread_id: str, from_id: str, change: dict) -> str:
        base = next(c for c in self.items if c["id"] == from_id and c["thread_id"] == thread_id)
        merged = {**base["state"], **change}
        return self.put(thread_id, base["step"], merged, parent_id=from_id)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


store = HistoryStore()
c1 = store.put("t1", 1, {"plan": "old"})
c2 = store.put("t1", 2, {"plan": "old", "status": "failed"}, parent_id=c1)

f1 = store.fork("t1", c1, {"plan": "new"})
print("all ids:", [c["id"] for c in store.items])

check("fork got a new id", f1 != c1, True)
check("original c1 state untouched", next(c for c in store.items if c["id"] == c1)["state"], {"plan": "old"})
check("original c2 still exists", any(c["id"] == c2 for c in store.items), True)
fork_row = next(c for c in store.items if c["id"] == f1)
check("fork links back to c1", fork_row["parent_id"], c1)
check("fork applied change", fork_row["state"], {"plan": "new"})
