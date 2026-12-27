# Exercise 28.3: Fork from an old checkpoint
#
# Write `fork(store, thread_id, step, change)`. `store` is a dictionary mapping
# `thread_id` to a list of checkpoints `{"id": str, "step": int, "state": dict,
# "parent_id": str | None}`. Find the first checkpoint in `store[thread_id]` matching
# `step`, build a new checkpoint with a fresh `"id"` (e.g. `f"{thread_id}_ck_{len(list) +
# 1}"`), `"step": step`, `"state"` merged with `change` (without mutating the old state),
# and `"parent_id"` equal to the matched checkpoint's `"id"`. Append it to
# `store[thread_id]` and return the new checkpoint dict. If no checkpoint matches `step`,
# raise `KeyError`.


def fork(store: dict, thread_id: str, step: int, change: dict) -> dict:
    return {}  # <- write this part


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


store = {
    "t1": [
        {"id": "t1_ck_1", "step": 1, "state": {"notes": ["a"], "mode": "fast"}, "parent_id": None},
        {"id": "t1_ck_2", "step": 2, "state": {"notes": ["a", "b"], "mode": "fast"}, "parent_id": "t1_ck_1"},
    ]
}

created = fork(store, "t1", 1, {"mode": "careful"})
check("appended third checkpoint", len(store["t1"]), 3)
check("parent points to step 1 id", created["parent_id"], "t1_ck_1")
check("new id assigned", created["id"] != "t1_ck_1", True)
check("state merged cleanly", created["state"], {"notes": ["a"], "mode": "careful"})
check("step 1 original untouched", store["t1"][0]["state"], {"notes": ["a"], "mode": "fast"})
