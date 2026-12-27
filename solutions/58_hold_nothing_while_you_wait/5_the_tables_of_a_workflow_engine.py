# Exercise 58.5: The tables of a workflow engine (about 45 minutes)
#
# This is the third design, down to its smallest useful core: an engine whose jobs hold
# nothing while they wait. Design the tables, and write the five functions.
#
# - `add(job)`: a new job, `ready` to run.
# - `claim()`: takes the job that has been ready the longest and returns `(job, news)`,
#   or `None` if none is ready. `news` is what it was woken with, and it's `None` the
#   first time. No other worker can claim that job until it has waited again.
# - `wait(job, key, until)`: the job lies down until a message with that `key` arrives,
#   or until the time `until`. If the message is there already, it's ready at once.
# - `deliver(key, body)`: a message arrives, perhaps before the job waits for it. The
#   same `key` can come twice, and only the first one counts.
# - `tick(now)`: every job that's still waiting, and whose `until` is `now` or earlier,
#   becomes ready with the news `"no answer"`.
#
# A job that's woken by the message gets its `body` as `news`. It's woken once for each
# wait, and never twice. The checks open the database again in the middle, so everything
# has to be in the tables. Other programs use them too, so look and change in one query,
# or inside one transaction.

import sqlite3


class Engine:
    def __init__(self, path):
        self.db = sqlite3.connect(path, isolation_level=None)
        self.db.executescript("""
            CREATE TABLE IF NOT EXISTS jobs (
                id PRIMARY KEY, state, turn INTEGER,
                waits_for, until, news);
            CREATE TABLE IF NOT EXISTS inbox (
                key PRIMARY KEY, body);
        """)

    # a new turn puts a job at the end of the line
    TURN = "(SELECT COALESCE(MAX(turn), 0) + 1 FROM jobs)"

    def add(self, job):
        self.db.execute(f"""
            INSERT INTO jobs (id, state, turn)
            VALUES (?, 'ready', {self.TURN})""", (job,))

    def claim(self):
        return self.db.execute("""
            UPDATE jobs SET state = 'running'
            WHERE id = (SELECT id FROM jobs
                        WHERE state = 'ready'
                        ORDER BY turn LIMIT 1)
            RETURNING id, news""").fetchone()

    def wait(self, job, key, until):
        self.db.execute("BEGIN IMMEDIATE")
        self.db.execute("""
            UPDATE jobs SET state = 'waiting',
                waits_for = ?, until = ?, news = NULL
            WHERE id = ?""", (key, until, job))
        self.wake(key)
        self.db.execute("COMMIT")

    def deliver(self, key, body):
        self.db.execute("BEGIN IMMEDIATE")
        self.db.execute("""INSERT OR IGNORE INTO inbox
                           VALUES (?, ?)""", (key, body))
        self.wake(key)
        self.db.execute("COMMIT")

    def wake(self, key):
        self.db.execute(f"""
            UPDATE jobs
            SET state = 'ready', turn = {self.TURN},
                news = (SELECT body FROM inbox
                        WHERE key = waits_for)
            WHERE state = 'waiting' AND waits_for = ?
              AND waits_for IN (SELECT key FROM inbox)
        """, (key,))

    def tick(self, now):
        self.db.execute(f"""
            UPDATE jobs SET state = 'ready',
                news = 'no answer', turn = {self.TURN}
            WHERE state = 'waiting' AND until <= ?
        """, (now,))


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import os
import tempfile

path = os.path.join(tempfile.mkdtemp(), "engine.db")
engine = Engine(path)
for job in ("zebra", "ant"):
    engine.add(job)
check("the first job", engine.claim(), ("zebra", None))
check("the second", engine.claim(), ("ant", None))
check("a job that's running can't be claimed", engine.claim(), None)

engine.wait("zebra", "review-9", until=500)
engine.wait("ant", "answer-4", until=300)
check("both are waiting", engine.claim(), None)
engine.deliver("answer-5", "for somebody else")
check("a message for nobody wakes nobody", engine.claim(), None)
engine.db.close()
engine = Engine(path)  # the engine is restarted
engine.deliver("answer-4", "use the new one")
check("after a restart, the message finds its job", engine.claim(), ("ant", "use the new one"))
engine.deliver("answer-4", "no, the old one")
check("the same message again changes nothing", engine.claim(), None)

engine.wait("ant", "answer-5", until=600)
check("a message that was early", engine.claim(), ("ant", "for somebody else"))
engine.wait("ant", "answer-6", until=700)
engine.tick(499)
check("nothing is due at 499", engine.claim(), None)
engine.tick(500)
check("one is due at 500", engine.claim(), ("zebra", "no answer"))
check("and only that one", engine.claim(), None)
engine.deliver("review-9", "yes")
engine.tick(550)
check("an answer that's too late doesn't wake a running job", engine.claim(), None)
engine.wait("zebra", "review-9", until=900)
check("but it's there if the job waits for it again", engine.claim(), ("zebra", "yes"))
engine.wait("zebra", "review-10", until=900)
engine.deliver("answer-6", "yes")
engine.deliver("review-10", "no")
engine.tick(900)
check("the one that has been ready longest comes first", engine.claim(), ("ant", "yes"))
check("woken by the message, and not again by the clock", engine.claim(), ("zebra", "no"))
check("each was woken once", engine.claim(), None)

engine.wait("zebra", "answer-4", until=1000)
check("of two messages with one key, the first one counts", engine.claim(), ("zebra", "use the new one"))

engine.wait("ant", "answer-7", until=2000)
engine.db.close()
engine = Engine(path)
check("still asleep after another restart", engine.claim(), None)
engine.add("bee")
engine.deliver("answer-7", "go on")
check("a new job that was ready first", engine.claim(), ("bee", None))
check("then the one that was woken", engine.claim(), ("ant", "go on"))
