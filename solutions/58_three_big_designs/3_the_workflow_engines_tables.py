# Exercise 58.3: The workflow engine's tables
#
# Write `init_engine_db()` using `sqlite3.connect(":memory:")` to create the four
# workflow-engine tables: - `runs(run_id TEXT PRIMARY KEY, status TEXT NOT NULL)` -
# `events(run_id TEXT NOT NULL, seq INTEGER NOT NULL, kind TEXT NOT NULL, PRIMARY KEY
# (run_id, seq))` - `leases(run_id TEXT PRIMARY KEY, worker_id TEXT NOT NULL, epoch
# INTEGER NOT NULL)` - `timers(timer_id TEXT PRIMARY KEY, run_id TEXT NOT NULL, due_at
# INTEGER NOT NULL)` Return the open `sqlite3.Connection`.

import sqlite3


def init_engine_db() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    conn.executescript(
        """
        CREATE TABLE runs (
            run_id TEXT PRIMARY KEY,
            status TEXT NOT NULL
        );
        CREATE TABLE events (
            run_id TEXT NOT NULL,
            seq INTEGER NOT NULL,
            kind TEXT NOT NULL,
            PRIMARY KEY (run_id, seq)
        );
        CREATE TABLE leases (
            run_id TEXT PRIMARY KEY,
            worker_id TEXT NOT NULL,
            epoch INTEGER NOT NULL
        );
        CREATE TABLE timers (
            timer_id TEXT PRIMARY KEY,
            run_id TEXT NOT NULL,
            due_at INTEGER NOT NULL
        );
        """
    )
    return conn


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


db = init_engine_db()
tables = {
    r[0]
    for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
}
check("all four tables exist", {"runs", "events", "leases", "timers"} <= tables, True)

db.execute("INSERT INTO runs VALUES ('r1', 'running')")
db.execute("INSERT INTO events VALUES ('r1', 1, 'started')")
dup_blocked = False
try:
    db.execute("INSERT INTO events VALUES ('r1', 1, 'duplicate')")
except sqlite3.IntegrityError:
    dup_blocked = True
check("duplicate (run_id, seq) rejected", dup_blocked, True)

db.execute("INSERT INTO leases VALUES ('r1', 'w1', 1)")
db.execute("INSERT INTO timers VALUES ('t1', 'r1', 1700000000)")
check("lease and timer rows written", (
    db.execute("SELECT epoch FROM leases WHERE run_id='r1'").fetchone(),
    db.execute("SELECT due_at FROM timers WHERE timer_id='t1'").fetchone(),
), ((1,), (1700000000,)))
