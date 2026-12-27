# Exercise 41.4: Fix the pull request (about 35 minutes)
#
# This is the code from "Read this code". The checks below are the morning when a customer
# uploads 1,000 contracts.
#
# These functions are ready to use, below the line. Read what each one says about itself
# first: `alone`, `room`, `take`, `give_back`, `hold_off`, `claim`, `charge`, `hand_back`,
# `save`, `waiting` and `add`. `RATE` is the limit in tokens a second.
#
# - `submit` counts a job as its own `tokens` plus `MOST`, the longest answer that it
#   may get. The customers take turns by tokens, so work out the wait as in exercise 41.3.
#   Return `("yes", seconds)`, or `("no", seconds over the promise)` if it's more than
#   `PROMISE`.
# - `work_once` waits first and chooses after. When there's no room or nothing to do, it
#   sleeps with no job in its hands, for as long as `room` says or for one second, and
#   returns. Whatever looks at the bucket and then acts on it goes inside one `with
#   alone(db):`. No sleeping in there, and no call to the model.
# - The bucket and the customer are both charged for the worst case before the call.
#   Afterwards both get back what wasn't used. `answer.used` is what the call really took,
#   with the document and the answer together.
# - When the provider says `Overloaded`, every worker stays away for `error.wait`
#   seconds. The job goes back in the line, and the customer isn't charged for it.

MOST = 4_000  # tokens in the longest answer


def submit(db, customer, doc, tokens):
    line = db.execute(
        """SELECT count(*) FROM jobs
           WHERE state = 'queued'""").fetchone()[0]
    if line >= 500:
        return None  # we're full
    db.execute("INSERT OR IGNORE INTO customers (name) "
               "VALUES (?)", (customer,))
    db.execute(
        """INSERT INTO jobs (customer, doc, tokens)
           VALUES (?, ?, ?)""", (customer, doc, tokens))
    return "yes"


class Worker:
    def __init__(self, db, model, clock):
        self.db, self.model = db, model
        self.clock = clock
        self.bucket = Bucket(1_000_000, size=80_000)

    def work_once(self):
        db, clock = self.db, self.clock
        row = db.execute(
            """UPDATE jobs SET state = 'running'
               WHERE id = (
                 SELECT id FROM jobs
                 JOIN customers ON name = customer
                 WHERE state = 'queued'
                 ORDER BY used, id LIMIT 1)
               RETURNING id, customer, doc, tokens"""
        ).fetchone()
        if row is None:
            clock.sleep(1)
            return
        job, customer, doc, tokens = row
        db.execute(
            """UPDATE customers SET used = used + 1
               WHERE name = ?""", (customer,))
        clock.sleep(self.bucket.take(tokens, clock.now()))
        while True:
            try:
                answer = self.model.ask(doc, MOST)
                break
            except Overloaded as error:
                clock.sleep(error.wait)
        db.execute(
            """UPDATE jobs SET state = 'done', answer = ?
               WHERE id = ?""", (answer.text, job))


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import sqlite3
from contextlib import contextmanager

RATE = 1_000_000 / 60  # tokens a second, for all of us together

# ---- The chapter's functions ----


@contextmanager
def alone(db):
    """Only one worker at a time gets in here. The others wait their turn."""
    db.execute("BEGIN IMMEDIATE")
    try:
        yield
    finally:
        db.execute("COMMIT")


def room(db, now):
    """How many seconds until the next call may go? 0 means now."""
    wait = take(db, 0, now)
    if not db.in_transaction and db.meanwhile:
        db.meanwhile()  # another worker, in between
    return wait


def take(db, tokens, now):
    """Takes tokens out of the bucket. It may go below zero."""
    level = db.execute(
        """UPDATE bucket SET at = :now,
             level = min(80000, level + (:now - at) * :rate) - :tokens
           RETURNING level""", {"now": now, "rate": RATE, "tokens": tokens}).fetchone()[0]
    return max(0, round(-level / RATE, 6))


def give_back(db, tokens):
    """Puts tokens back that a call didn't use."""
    db.execute("UPDATE bucket SET level = level + ?", (tokens,))


def hold_off(db, seconds, now):
    """No worker may call for this many seconds."""
    take(db, 0, now)
    db.execute("UPDATE bucket SET level = min(level, ?)", (-seconds * RATE,))


def claim(db):
    """The next job of the customer that has had the least.

    Gives (job, customer, doc, tokens), or None. The tokens are the ones that
    you gave to `add`. It doesn't charge anyone for them.
    """
    job = db.execute(
        """UPDATE jobs SET state = 'running' WHERE id = (
             SELECT id FROM jobs JOIN customers ON name = customer
             WHERE state = 'queued' ORDER BY used, id LIMIT 1)
           RETURNING id, customer, doc, tokens""").fetchone()
    if job:
        db.execute("UPDATE line SET floor = (SELECT used FROM customers WHERE name = ?)", (job[1],))
    return job


def charge(db, customer, tokens):
    """Adds to what this customer has had. Below zero takes it off again."""
    db.execute("UPDATE customers SET used = used + ? WHERE name = ?", (tokens, customer))


def hand_back(db, job):
    """Back in the line, at its old place."""
    db.execute("UPDATE jobs SET state = 'queued' WHERE id = ?", (job,))


def save(db, job, text):
    """It's done, and this is the answer."""
    db.execute("UPDATE jobs SET state = 'done', answer = ? WHERE id = ?", (text, job))


def waiting(db):
    """The tokens that each customer has in the line, as a dict."""
    return dict(db.execute("SELECT customer, sum(tokens) FROM jobs WHERE state = 'queued' GROUP BY customer"))


def add(db, customer, doc, tokens):
    """Puts a job in the line. A customer that's new starts level with the others."""
    db.execute("INSERT OR IGNORE INTO customers (name) VALUES (?)", (customer,))
    db.execute("UPDATE customers SET used = max(used, (SELECT floor FROM line)) WHERE name = ?", (customer,))
    db.execute("INSERT INTO jobs (customer, doc, tokens) VALUES (?, ?, ?)", (customer, doc, tokens))


# ---- The morning ----
class Database(sqlite3.Connection):
    meanwhile = None


class Bucket:
    """What the pull request used: a bucket in one worker's memory."""

    def __init__(self, per_minute, size):
        self.rate, self.size, self.level, self.at = per_minute / 60, size, size, 0

    def take(self, tokens, now):
        self.level = min(self.size, self.level + (now - self.at) * self.rate) - tokens
        self.at = now
        return max(0, -self.level / self.rate)


class Overloaded(Exception):
    def __init__(self, wait):
        self.wait = wait


class Clock:
    def __init__(self, db):
        self.t, self.db, self.held, self.locked, self.asleep = 0, db, 0, False, None

    def now(self):
        return self.t

    def sleep(self, seconds):
        self.held = max(self.held, count(self.db, "running"))
        self.locked = self.locked or self.db.in_transaction
        self.t += seconds
        if self.asleep:
            what, self.asleep = self.asleep, None
            what()


class Model:
    def __init__(self, db, clock, wrote=500):
        self.db, self.clock, self.wrote = db, clock, wrote
        self.docs, self.tokens, self.refuse, self.locked, self.before = [], 0, [], False, None

    def ask(self, doc, max_tokens):
        self.locked = self.locked or self.db.in_transaction
        if self.refuse:
            raise Overloaded(self.refuse.pop(0))
        if self.before:
            self.before()
        read = 40_000 if doc == "contract" else 2_000
        self.docs.append(doc)
        self.tokens += read + self.wrote
        return type("Answer", (), {"text": f"about the {doc}", "used": read + self.wrote})()


def count(db, state):
    return db.execute("SELECT count(*) FROM jobs WHERE state = ?", (state,)).fetchone()[0]


def used(db, customer):
    return db.execute("SELECT used FROM customers WHERE name = ?", (customer,)).fetchone()[0]


def level(db):
    return round(db.execute("SELECT level FROM bucket").fetchone()[0])


def morning(**about):
    db = sqlite3.connect(":memory:", isolation_level=None, factory=Database)
    db.execute("CREATE TABLE bucket (level REAL, at REAL)")
    db.execute("INSERT INTO bucket VALUES (80000, 0)")
    db.execute("CREATE TABLE line (floor REAL)")
    db.execute("INSERT INTO line VALUES (0)")
    db.execute("CREATE TABLE customers (name TEXT PRIMARY KEY, used REAL DEFAULT 0)")
    db.execute("CREATE TABLE jobs (id INTEGER PRIMARY KEY, customer TEXT, doc TEXT, tokens INT, state TEXT DEFAULT 'queued', answer TEXT)")
    clock = Clock(db)
    model = Model(db, clock, **about)
    return db, clock, model, Worker(db, model, clock)


def say(what):
    return (what[0], round(what[1], 1)) if isinstance(what, tuple) else what


db, clock, model, worker = morning()
check("one question, and the wait that's promised", say(submit(db, "B", "question", 2_000)), ("yes", 0.4))
worker.work_once()
check("it's answered", db.execute("SELECT state, answer FROM jobs").fetchone(), ("done", "about the question"))
check("the customer is charged for what it used, and not for the worst case", used(db, "B"), 2_500)
check("and so is the bucket", level(db), 77_500)
before = clock.t
worker.work_once()
check("nothing to do: it waits a second", clock.t - before, 1)

db, clock, model, worker = morning()
said = [submit(db, "A", "contract", 40_000) for _ in range(1_400)]
check("A sends 1,400 contracts: how many are a yes", sum(bool(s) and s[0] == "yes" for s in said), 1_363)
check("the last yes", say(said[1_362]), ("yes", 3598.3))
check("the first no", say(said[1_363]), ("no", 1.0))
check("and only the ones with a yes are in the line", count(db, "queued"), 1_363)
check("B still hears", say(submit(db, "B", "question", 2_000)), ("yes", 0.7))

db, clock, model, worker = morning()
for _ in range(20):
    submit(db, "A", "contract", 40_000)
crew = [worker, *(Worker(db, model, clock) for _ in range(4))]
for n in range(5):
    crew[n].work_once()
check(f"five workers in the first second: {len(model.docs)} contracts, and 3 is the most", len(model.docs) <= 3, True)
check("while they waited, the jobs in their hands", clock.held, 0)

db, clock, model, worker = morning()
for _ in range(400):
    submit(db, "A", "contract", 40_000)
crew = [worker, *(Worker(db, model, clock) for _ in range(4))]
while clock.t < 120:
    for each in crew:
        each.work_once()
check(f"five workers for two minutes: {model.tokens:,} tokens, and 2 million and a full bucket is the limit, give or take a contract", model.tokens <= 2_160_000, True)
check("and not far under it", model.tokens >= 1_800_000, True)

db, clock, model, worker = morning()
for _ in range(50):
    submit(db, "A", "contract", 40_000)
while clock.t == 0:
    worker.work_once()
take(db, 100_000, clock.now())
clock.asleep = lambda: submit(db, "B", "question", 2_000)
n = len(model.docs)
while len(model.docs) == n:
    worker.work_once()
check("B asks while the worker waits for the bucket: the next call is for", model.docs[-1], "question")

db, clock, model, worker = morning()
for _ in range(50):
    submit(db, "A", "contract", 40_000)
    submit(db, "B", "question", 2_000)
while "question" in model.docs[-1:] or model.docs.count("question") < 16:
    worker.work_once()
check("turns go by tokens: 16 questions went out beside this many contracts", model.docs.count("contract") <= 3, True)

db, clock, model, worker = morning()
submit(db, "A", "contract", 40_000)
seen = []
model.before = lambda: seen.append((level(db), used(db, "A")))
worker.work_once()
check("during the call, the bucket and the customer are charged for the worst case", seen, [(36_000, 44_000)])

db, clock, model, worker = morning()
submit(db, "A", "contract", 40_000)
submit(db, "A", "contract", 40_000)
take(db, 80_000, 0)


def other():
    db.meanwhile = None
    take(db, 44_000, 0)


db.meanwhile = other
worker.work_once()
check("another worker acts at the same moment: the bucket never goes further below zero than one job", level(db) >= -44_000, True)

db, clock, model, worker = morning()
submit(db, "A", "contract", 40_000)
model.refuse = [30]
start = clock.t
worker.work_once()
check("the provider says no: the job is", db.execute("SELECT state FROM jobs").fetchone()[0], "queued")
check("the customer is charged", used(db, "A"), 0)
check("and every worker stays away for about 30 seconds", round(room(db, start)), 30)
Worker(db, model, clock).work_once()
check("so a second worker doesn't call either", model.docs, [])
for _ in range(9):
    worker.work_once()
check("half a minute later it's done", (count(db, "done"), clock.t >= start + 30), (1, True))
check("no worker slept with a job in its hands", clock.held, 0)
check("or while it kept all the others out", clock.locked or model.locked, False)
