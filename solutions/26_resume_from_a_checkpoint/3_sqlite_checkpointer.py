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
        self.conn = sqlite3.connect(path)
        self.conn.execute(
            "CREATE TABLE IF NOT EXISTS checkpoints ("
            "thread_id TEXT, step INTEGER, state TEXT, next_node TEXT, "
            "PRIMARY KEY (thread_id, step))"
        )
        self.conn.commit()

    def put(self, thread_id: str, step: int, state: dict, next_node: str) -> None:
        self.conn.execute(
            "INSERT OR REPLACE INTO checkpoints (thread_id, step, state, next_node) VALUES (?, ?, ?, ?)",
            (thread_id, step, json.dumps(state), next_node),
        )
        self.conn.commit()

    def latest(self, thread_id: str):
        row = self.conn.execute(
            "SELECT step, state, next_node FROM checkpoints WHERE thread_id = ? ORDER BY step DESC LIMIT 1",
            (thread_id,),
        ).fetchone()
        if row is None:
            return None
        return {"step": row[0], "state": json.loads(row[1]), "next_node": row[2]}

    def history(self, thread_id: str) -> list[dict]:
        rows = self.conn.execute(
            "SELECT step, state, next_node FROM checkpoints WHERE thread_id = ? ORDER BY step DESC",
            (thread_id,),
        ).fetchall()
        return [{"step": r[0], "state": json.loads(r[1]), "next_node": r[2]} for r in rows]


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
