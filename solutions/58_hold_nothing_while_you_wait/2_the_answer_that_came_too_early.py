# Exercise 58.2: The answer that came too early (about 15 minutes)
#
# The agent asks its question, gives back its sandbox, and then writes down what it's
# waiting for. A developer with the chat open can answer in between. `deliver` looks for a
# job that's waiting, finds none, and does nothing more. Then the job goes to sleep, and
# it never wakes up.
#
# Fix `wait_for`, so that a job whose answer is already in the inbox is `ready` at once.
# An answer to another question must not wake it. Look and change in one query.
#
# `deliver` is right as it is.

import sqlite3

db = sqlite3.connect(":memory:", isolation_level=None)
db.executescript("""
    CREATE TABLE jobs (id, state, waits_for);
    CREATE TABLE inbox (question PRIMARY KEY, answer);
""")


def deliver(question, answer):
    db.execute("INSERT OR IGNORE INTO inbox VALUES (?, ?)",
               (question, answer))
    db.execute("""UPDATE jobs SET state = 'ready'
                  WHERE state = 'waiting' AND waits_for = ?""",
               (question,))


def wait_for(job, question):
    db.execute("""
        UPDATE jobs SET waits_for = :question,
            state = CASE WHEN EXISTS (
                SELECT 1 FROM inbox WHERE question = :question)
                THEN 'ready' ELSE 'waiting' END
        WHERE id = :job
    """, {"question": question, "job": job})


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def state(job):
    return db.execute("SELECT state, waits_for FROM jobs WHERE id = ?", (job,)).fetchone()


for job in (71, 72, 73, 74):
    db.execute("INSERT INTO jobs VALUES (?, 'running', NULL)", (job,))
wait_for(71, "71-1")
check("a job with no answer yet", state(71), ("waiting", "71-1"))
check("the others are left alone", state(72), ("running", None))
deliver("71-1", "yes")
check("and then the answer comes", state(71), ("ready", "71-1"))
deliver("72-1", "use the old library")
check("an answer that's early wakes nobody yet", state(72), ("running", None))
wait_for(72, "72-1")
check("and the job finds it when it lies down", state(72), ("ready", "72-1"))
wait_for(73, "73-1")
check("somebody else's answer doesn't wake it", state(73), ("waiting", "73-1"))
wait_for(72, "72-2")
check("nor does the answer to its last question", state(72), ("waiting", "72-2"))
deliver("74-1", None)
wait_for(74, "74-1")
check("an empty answer is an answer too", state(74), ("ready", "74-1"))
