# Exercise 43.4: Fix the pull request (about 30 minutes)
#
# This is the record from "Read this code". Make it tell the truth on a bad day.
#
# `run_job` does one try. The table `runs` has `id`, `trace`, `started`, `ended`, `cents`,
# `error` and `papers`.
#
# - The row is there, with the job's own ID (`job["id"]`) as its `trace`, before the
#   agent starts.
# - When the agent is done, `ended` and `cents` are filled in, also after an error.
#   `agent.spent` is what the last run cost, whether or not it worked.
# - After an error, `error` says something about it, and `run_job` returns `None`, as it
#   does now. Otherwise `error` stays empty.
# - `papers` is up to you.
#
# `dashboard(db, now)` returns a dict. The table `outcomes` has one row for each finished
# job: `job`, `how` (`"accepted"` or `"clerk"`) and `at`, the time.
#
# - `jobs`: how many different jobs have been started
# - `accepted`, `clerk` and `open`: how many ended in each way, and how many haven't
#   ended
# - `p95`: of the seconds from the start of a job's first run to its outcome. For an
#   open job, up to `now`. `None` if there are no jobs
# - `cents`: all the money, for each finished job. That's every run, and `CLERK` cents
#   for each job that a clerk finished, divided by the accepted jobs and the clerk's
#   together. `None` if nothing is finished. A run that's still open has no `cents` yet,
#   so it counts as 0

import uuid


def run_job(db, job, agent, clock):
    trace = str(uuid.uuid4())
    started = clock.now()
    try:
        answer = agent.run(job)
    except Exception as error:
        print("failed:", job["id"], error)
        return None
    db.execute(
        """INSERT INTO runs
             (trace, started, ended, cents, papers)
           VALUES (?, ?, ?, ?, ?)""",
        (trace, started, clock.now(), agent.spent,
         job["papers"]))
    return answer


def dashboard(db, now):
    rows = db.execute("""
        SELECT ended - started, cents, error FROM runs
    """).fetchall()
    seconds = [r[0] for r in rows]
    total = sum(r[1] for r in rows)
    worked = [r for r in rows if r[2] is None]
    return {
        "jobs": len(rows),
        "p95": percentile(seconds, 95),
        "cents": total / len(worked),
    }


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import math
import sqlite3

CLERK = 750  # cents for one declaration


def percentile(times, p):
    in_order = sorted(times)
    return in_order[math.ceil(p / 100 * len(in_order)) - 1]


# ---- A bad day ----
class Killed(BaseException):
    """The worker's process is gone."""


class Clock:
    t = 0

    def now(self):
        return self.t


class Tables:
    """The database. After the process has been killed, nothing that it does arrives here."""

    def __init__(self):
        self.db = sqlite3.connect(":memory:", isolation_level=None)
        self.db.execute("CREATE TABLE runs (id INTEGER PRIMARY KEY, trace TEXT, started INTEGER, ended INTEGER, cents INTEGER, error TEXT, papers TEXT)")
        self.db.execute("CREATE TABLE outcomes (job TEXT, how TEXT, at INTEGER)")
        self.gone = False

    def execute(self, sql, values=()):
        if self.gone:
            raise Killed
        return self.db.execute(sql, values)

    def commit(self):
        pass

    def __enter__(self):
        return self

    def __exit__(self, *_):
        return False


class Agent:
    """Each run takes some seconds, costs some cents, and may go wrong."""

    def __init__(self, db, clock):
        self.db, self.clock, self.spent = db, clock, 0

    def plan(self, seconds=30, cents=10, error=None):
        self.seconds, self.cents, self.error = seconds, cents, error
        return self

    def run(self, job):
        self.during = self.db.db.execute("SELECT trace, started, ended FROM runs ORDER BY id").fetchall()
        self.spent = 0
        self.clock.t += self.seconds
        self.spent = self.cents
        if self.error:
            self.db.gone = isinstance(self.error, Killed)
            raise self.error
        return "a form"


def rows(db, columns):
    return db.db.execute(f"SELECT {columns} FROM runs ORDER BY id").fetchall()


db, clock = Tables(), Clock()
agent, job = Agent(db, clock), {"id": "D-5514", "kind": "mixed", "papers": "40 lamps"}
clock.t = 100
check("a run gives back the agent's answer", run_job(db, job, agent.plan(seconds=30, cents=10), clock), "a form")
check("while the agent works, the row says", agent.during, [("D-5514", 100, None)])
check("and afterwards", rows(db, "trace, started, ended, cents, error"), [("D-5514", 100, 130, 10, None)])
check("no outcome yet: nothing is finished", dashboard(db, now=160), {"jobs": 1, "accepted": 0, "clerk": 0, "open": 1, "p95": 60, "cents": None})

clock.t = 250
check("a run with an error gives None", run_job(db, job, agent.plan(seconds=12, cents=7, error=ValueError("the papers won't open")), clock), None)
check("its row has an end and its cost", rows(db, "trace, started, ended, cents")[1:], [("D-5514", 250, 262, 7)])
check("and it says that there was an error", bool(rows(db, "error")[1][0]), True)

clock.t = 400
try:
    run_job(db, job, agent.plan(seconds=9, cents=5, error=Killed()), clock)
except Killed:
    pass
db.gone = False
check("a killed worker leaves a row without an end", rows(db, "trace, started, ended")[2:], [("D-5514", 400, None)])
check("three tries are one job", dashboard(db, now=500), {"jobs": 1, "accepted": 0, "clerk": 0, "open": 1, "p95": 400, "cents": None})
db.execute("INSERT INTO outcomes VALUES ('D-5514', 'clerk', 72100)")
check("a clerk finishes it the next day", dashboard(db, now=90_000), {"jobs": 1, "accepted": 0, "clerk": 1, "open": 0, "p95": 72_000, "cents": 767.0})


def day(accepted, clerk, waiting):
    """Runs of 20 seconds and 10 cents, one job every 100 seconds. The clerk's jobs and the open ones had three."""
    db, clock = Tables(), Clock()
    agent = Agent(db, clock).plan(seconds=20, cents=10)
    ways = ["accepted"] * accepted + ["clerk"] * clerk + [None] * waiting
    for i, way in enumerate(ways):
        clock.t = i * 100
        for _ in range(1 if way == "accepted" else 3):
            run_job(db, {"id": f"D-{i}", "kind": "simple", "papers": "40 lamps"}, agent, clock)
        if way:
            db.execute("INSERT INTO outcomes VALUES (?, ?, ?)", (f"D-{i}", way, i * 100 + (50 if way == "accepted" else 70_000)))
    return dashboard(db, now=len(ways) * 100 + 5_000)


check("a day with 18 accepted, and 2 for a clerk", day(18, 2, 0), {"jobs": 20, "accepted": 18, "clerk": 2, "open": 0, "p95": 70_000, "cents": (18 * 10 + 6 * 10 + 1_500) / 20})
check("the same, with 5 that are still open", day(18, 0, 5), {"jobs": 23, "accepted": 18, "clerk": 0, "open": 5, "p95": 5_400, "cents": (18 * 10 + 15 * 10) / 18})
check("a day on which nothing was accepted", day(0, 3, 1), {"jobs": 4, "accepted": 0, "clerk": 3, "open": 1, "p95": 70_000, "cents": (120 + 2_250) / 3})
check("before the first job", dashboard(Tables(), now=5), {"jobs": 0, "accepted": 0, "clerk": 0, "open": 0, "p95": None, "cents": None})
