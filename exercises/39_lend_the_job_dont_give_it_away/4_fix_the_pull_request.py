# Exercise 39.4: Fix the pull request (about 30 minutes)
#
# This is the worker from "Read this code". It works on a quiet day, and the checks below
# are a bad one.
#
# The chapter's functions are ready to use, below the line: `claim`, `renew`, `save`,
# `hand_back`, `set_aside`, `fail`, `supported` and `send_saved`. So most of the fixing is
# deciding which one to call, and when. Read what each one says about itself first.
# `claim`, for example, gives you `(job, token, doc)`.
#
# `model.read(doc)` gives you the answer so far, again and again as it streams in, and the
# last one is complete. It raises `Overloaded` when the provider is busy, and `error.wait`
# is how many seconds to stay away. It raises `ValueError` when the file will never open.
# Anything else that it raises is new to you.
#
# The pieces are ten seconds apart here, so renew at every one. Now and then a model gets
# stuck and never stops writing. Give each read five minutes at most, and count that as a
# try.
#
# An answer that isn't supported goes to `review`, and only a `done` one is sent.

import uuid

LEASE = 30  # seconds


def work_once(db, model, claims, clock):
    now = clock.now()
    row = db.execute(
        """SELECT id, doc FROM jobs
           WHERE (state = 'queued' AND run_after <= :now)
              OR (state = 'running' AND lease_until <= :now)
           ORDER BY id LIMIT 1""", {"now": now}).fetchone()
    if row is None:
        clock.sleep(1)
        return
    job, doc = row
    db.execute(
        """UPDATE jobs SET state = 'running',
                           lease_until = ?
           WHERE id = ?""", (now + LEASE, job))
    try:
        # it streams, and a big file takes a minute
        *_, answer = model.read(doc)
        key = str(uuid.uuid4())
        claims.post(job, answer["amount"], key)
        db.execute(
            """UPDATE jobs SET state = 'done', answer = ?
               WHERE id = ?""", (answer["amount"], job))
    except Exception as error:
        print("failed:", job, error)
        db.execute(
            """UPDATE jobs SET state = 'queued',
                               attempts = attempts + 1
               WHERE id = ?""", (job,))
        db.execute(
            """UPDATE jobs SET state = 'dead'
               WHERE id = ? AND attempts >= 3""", (job,))


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import sqlite3

# ---- The chapter's functions ----


def claim(db, now):
    """Takes a file for 30 seconds, and counts the try.

    Gives (job, token, doc), or None if there's nothing to do.
    """
    db.execute(
        """UPDATE jobs SET state = 'dead'
           WHERE state = 'running' AND lease_until <= ?
             AND attempts >= 3""", (now,))
    return db.execute(
        """UPDATE jobs SET state = 'running', lease_until = :now + 30,
                           token = token + 1, attempts = attempts + 1
           WHERE id = (SELECT id FROM jobs
                       WHERE (state = 'queued' AND run_after <= :now)
                          OR (state = 'running' AND lease_until <= :now)
                       ORDER BY id LIMIT 1)
           RETURNING id, token, doc""", {"now": now}).fetchone()


def change(db, job, token, what, *values):
    """Changes the row, but only for the worker that has the file."""
    done = db.execute(
        f"""UPDATE jobs SET {what}
            WHERE id = ? AND token = ? AND state = 'running'""",
        (*values, job, token))
    return done.rowcount == 1


def renew(db, job, token, now):
    """Asks for 30 seconds more. False means that you've lost the file."""
    return change(db, job, token, "lease_until = ?", now + 30)


def save(db, job, token, answer, state="done"):
    """Puts it in "done" or "review". False means that you were late."""
    return change(db, job, token, "answer = ?, state = ?", answer, state)


def hand_back(db, job, token, until):
    """It isn't the file's fault, so the try doesn't count.

    No worker can take the file before `until`.
    """
    return change(db, job, token, """state = 'queued',
        attempts = attempts - 1, run_after = ?""", until)


def set_aside(db, job, token):
    """No try will ever help, so an engineer gets it now."""
    return change(db, job, token, "state = 'dead'")


def fail(db, job, token):
    """It might help. Back in the queue, or dead after three tries."""
    return change(db, job, token, """state = CASE
        WHEN attempts >= 3 THEN 'dead' ELSE 'queued' END""")


def supported(value, quote, text):
    """Is the quote in the file, and the value in the quote?"""
    def tidy(words):
        return " ".join(words.lower().split())
    found = tidy(quote) in tidy(text)
    return found and tidy(value) in tidy(quote)


def send_saved(db, claims):
    """Posts every answer that's done and not sent, whoever saved it.

    An answer that's refused is tried again next time, and it doesn't
    hold up the others.
    """
    rows = db.execute("""SELECT id, answer FROM jobs
                         WHERE state = 'done' AND sent = 0""")
    for job, answer in rows.fetchall():
        try:
            claims.post(job, answer, key=f"claim-{job}")
        except Exception:
            continue
        db.execute("UPDATE jobs SET sent = 1 WHERE id = ?", (job,))


# ---- A bad day ----
class Overloaded(Exception):
    wait = 60


class Died(BaseException):
    """The worker's process is gone."""


class Clock:
    t = 0

    def now(self):
        return self.t

    def sleep(self, seconds):
        self.t += seconds


class Claims:
    """The claims system. It ignores a key that it has seen before."""

    def __init__(self):
        self.seen, self.got, self.worker_dies, self.down = set(), [], "", False

    def post(self, job, amount, key):
        if self.down:
            raise ConnectionError("the claims system is down")
        when, self.worker_dies = self.worker_dies, ""
        if when == "before":
            raise Died
        if key not in self.seen:
            self.seen.add(key)
            self.got.append((job, amount))
        if when == "after":
            raise Died


class Model:
    def __init__(self, clock, amount="$4,100", quote="", pieces=2, down_until=0, meanwhile=lambda: None):
        self.clock, self.amount, self.quote = clock, amount, quote or f"paid {amount}"
        self.pieces, self.down_until, self.meanwhile = pieces, down_until, meanwhile
        self.reads = self.given = 0
        self.at_the_end = lambda: None

    def read(self, doc):
        self.reads += 1
        if doc == "bomb":
            raise Died
        if doc == "broken":
            raise ValueError("the PDF won't open")
        if doc == "strange":
            raise RuntimeError("an error that your worker has never seen")
        if self.clock.now() < self.down_until:
            self.clock.sleep(3)
            raise Overloaded
        for n in range(self.pieces):
            self.clock.sleep(10)
            self.meanwhile()
            self.given += 1
            yield {"amount": self.amount, "quote": self.quote if n == self.pieces - 1 else self.quote[:4]}
        self.at_the_end()


class TwoAtOnce:
    """The database, with a second worker that claims a file straight after our first query."""

    def __init__(self, db, clock):
        self.db, self.clock, self.other = db, clock, None

    def execute(self, sql, values=()):
        cursor = self.db.execute(sql, values)
        rows = cursor.fetchall()
        asked = sql.upper()
        if self.other is None and ("RETURNING" in asked or ("SELECT" in asked and "QUEUED" in asked)):
            self.other = claim(self.db, self.clock.now())
        return type("Rows", (), {"fetchone": lambda _: rows[0] if rows else None, "fetchall": lambda _: rows, "rowcount": cursor.rowcount})()

    def commit(self):
        pass

    def __enter__(self):
        return self

    def __exit__(self, *_):
        return False


def day(*docs, **about):
    db, clock = sqlite3.connect(":memory:", isolation_level=None), Clock()
    db.execute(
        "CREATE TABLE jobs (id INTEGER PRIMARY KEY, doc TEXT, state TEXT DEFAULT 'queued', lease_until INTEGER DEFAULT 0, "
        "token INTEGER DEFAULT 0, attempts INTEGER DEFAULT 0, run_after INTEGER DEFAULT 0, answer TEXT, sent INTEGER DEFAULT 0)"
    )
    db.executemany("INSERT INTO jobs (doc) VALUES (?)", [(doc,) for doc in docs])
    return db, clock, Claims(), Model(clock, **about)


def state(db, job=1):
    return db.execute("SELECT state FROM jobs WHERE id = ?", (job,)).fetchone()[0]


def work_until(db, model, claims, clock, end):
    for _ in range(1000):
        if clock.now() >= end:
            break
        try:
            work_once(db, model, claims, clock)
        except Died:
            clock.sleep(5)  # and a new worker starts


ROOF = "The roof was repaired in May, and we paid $4,100 for it."

db, clock, claims, model = day(ROOF)
work_until(db, model, claims, clock, 60)
check("a quiet day: the file is", state(db), "done")
check("the claims system has", claims.got, [(1, "$4,100")])

db, clock, claims, model = day()
work_once(db, model, claims, clock)
check("nothing to do: it waits before it asks again", clock.now() > 0, True)

db, clock, claims, model = day(ROOF, ROOF)
both = TwoAtOnce(db, clock)
work_once(both, model, claims, clock)
check("two workers at once: ours has file 1, and the other one has", both.other and both.other[0], 2)

taken = []
db, clock, claims, model = day(ROOF, pieces=6)
model.meanwhile = lambda: taken.extend(filter(None, [claim(db, clock.now())]))
work_once(db, model, claims, clock)
check("a file that takes 60 seconds: other workers got", taken, [])
check("and it's", state(db), "done")

db, clock, claims, model = day(ROOF, pieces=24)
work_once(db, model, claims, clock)
check("a file that takes four minutes: it's", state(db), "done")

db, clock, claims, model = day(ROOF, pieces=2000)
work_until(db, model, claims, clock, 3000)
check("a model that never stops writing: the file is, after this many tries", (state(db), model.reads), ("dead", 3))


def freeze(error=None):
    """After the first piece, our worker stops for 40 seconds. Another one takes the file and finishes it."""
    if model.given == 1:
        clock.sleep(40)
        got = claim(db, clock.now())
        check("a worker that froze for 40 seconds: another one can take its file", got is not None, True)
        job, token, _ = got
        save(db, job, token, "$3,900")
        send_saved(db, claims)
        if error:
            raise error


db, clock, claims, model = day(ROOF, pieces=6, meanwhile=lambda: freeze())
work_once(db, model, claims, clock)
check("a worker that froze: the answer is still the other one's", db.execute("SELECT answer FROM jobs").fetchone()[0], "$3,900")
check("and so is the claims system's", claims.got, [(1, "$3,900")])
check("it stopped reading once it had lost the file", model.given <= 2, True)

for error, name in ((Overloaded(), "the provider is busy"), (ValueError(), "the file won't open"), (RuntimeError("an error that your worker has never seen"), "a strange error")):
    db, clock, claims, model = day(ROOF, pieces=6, meanwhile=lambda: freeze(error))
    work_once(db, model, claims, clock)
    check(f"it froze, and then its call failed ({name}): the other one's file is still", state(db), "done")


def late(saved):
    """After the last piece, our worker stops for 40 seconds. Another one takes the file, and may have saved it."""
    clock.sleep(40)
    job, token, _ = claim(db, clock.now())
    if saved:
        save(db, job, token, "$3,900")


db, clock, claims, model = day(ROOF)
model.at_the_end = lambda: late(saved=True)
work_once(db, model, claims, clock)
send_saved(db, claims)  # the other one sends it now
check("a worker that froze just before it saved: the claims system has", claims.got, [(1, "$3,900")])

db, clock, claims, model = day(ROOF)
model.at_the_end = lambda: late(saved=False)
work_once(db, model, claims, clock)
check("the same, while the other one is still reading: the file is", state(db), "running")

db, clock, claims, model = day("bomb")
try:
    work_once(db, model, claims, clock)
except Died:
    pass
check("a dead worker can't write anything, so after a crash the file is still", state(db), "running")

db, clock, claims, model = day("bomb")
work_until(db, model, claims, clock, 300)
check("a file that kills every worker: it's", state(db), "dead")
check("after this many tries", model.reads, 3)

db, clock, claims, model = day("broken")
work_until(db, model, claims, clock, 300)
check("a file that will never open: it's, after this many tries", (state(db), model.reads), ("dead", 1))

db, clock, claims, model = day("strange")
work_until(db, model, claims, clock, 300)
check("an error that's new to you: it's, after this many tries", (state(db), model.reads), ("dead", 3))

db, clock, claims, model = day(ROOF, down_until=600)
work_once(db, model, claims, clock)
check("the provider is down: the file goes back, and gets its try back", db.execute("SELECT state, attempts FROM jobs").fetchone(), ("queued", 0))
work_until(db, model, claims, clock, 900)
check("ten minutes later, the file is", state(db), "done")
check(f"without hammering the provider: {model.reads} calls, and 12 is plenty", model.reads <= 12, True)

db, clock, claims, model = day(ROOF, amount="$9,999")
work_once(db, model, claims, clock)
check("a quote that isn't in the file: it goes to", state(db), "review")
check("and the claims system has", claims.got, [])

db, clock, claims, model = day(ROOF, amount="$41,000", quote="we paid $4,100")
work_once(db, model, claims, clock)
check("a real quote that doesn't have the value in it: it goes to", state(db), "review")

db, clock, claims, model = day(ROOF)
claims.down = True
work_until(db, model, claims, clock, 100)
claims.down = False
work_until(db, model, claims, clock, 200)
check("the claims system was down for a while: it has", claims.got, [(1, "$4,100")])
check("and the file was read only", model.reads, 1)

for when in ("before", "after"):
    db, clock, claims, model = day(ROOF)
    claims.worker_dies = when
    work_until(db, model, claims, clock, 200)
    check(f"a crash just {when} the answer is sent: the claims system has", claims.got, [(1, "$4,100")])
