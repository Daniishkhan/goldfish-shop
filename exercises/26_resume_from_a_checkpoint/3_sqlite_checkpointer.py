# Exercise 26.3: SQLite checkpointer
#
# Write `SqliteCheckpointer(path)` backed by Python's `sqlite3`. Implement three methods:
# `put(thread_id, step, state, next_node)` storing `state` as JSON, `latest(thread_id)`
# returning `{"step": int, "state": dict, "next_node": str}` for the highest `step` (or
# `None` if missing), and `history(thread_id)` returning all checkpoints for that thread
# ordered from newest `step` to oldest.

import json
import sqlite3


class SqliteCheckpointer:
    def __init__(self, path: str = ":memory:"):
        pass  # <- write this part

    def put(self, thread_id: str, step: int, state: dict, next_node: str) -> None:
        pass  # <- write this part

    def latest(self, thread_id: str):
        return None  # <- write this part

    def history(self, thread_id: str) -> list[dict]:
        return []  # <- write this part


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


cp = SqliteCheckpointer(":memory:")
check("empty thread returns None", cp.latest("t1"), None)
check("empty history is []", cp.history("t1"), [])

cp.put("t1", 1, {"notes": ["late"]}, "review")
cp.put("t2", 1, {"notes": ["other"]}, "draft")
cp.put("t1", 2, {"notes": ["late", "ok"]}, "__end__")

check("latest on t1 is step 2", cp.latest("t1"), {"step": 2, "state": {"notes": ["late", "ok"]}, "next_node": "__end__"})
check("t2 stayed isolated", cp.latest("t2"), {"step": 1, "state": {"notes": ["other"]}, "next_node": "draft"})
check("history newest first", [c["step"] for c in cp.history("t1")], [2, 1])
