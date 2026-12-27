# Exercise 27.4: Fix the pull request (about 30 minutes)
#
# This is the code from "Read this code". `work` is run from the top each time that
# there's news about an order: when it comes in, when a person answers, when its details
# change, or when a worker died. It returns `"waiting"`, `"cancelled"` or `"shipped"`.
#
# The chapter's functions are ready to use, below the line: `once`, `ask` and `answer`.
# Read what each one says about itself first.
#
# - `model.read(email)` gives a dict with `pumps` and `summary`. It may give another
#   number the next time.
# - `shop.price()` is today's price for one pump. `shop.charge(job, amount, key)` and
#   `shop.ship(job, pumps, key)` remember a key for 24 hours, and no longer.
# - What a person is shown has to be a dict with exactly two things in it, `pumps` and
#   `total`.
# - If the price changes while the question is waiting, ask again. Once `work` has
#   accepted a yes, the deal is fixed: charge what the person saw, and don't ask again.
# - Charge first, and then ship. After a "no", nothing has been charged, and nothing
#   needs paying back.
# - `on_click` gets a dict with `question`, `job`, `answer` and `who`. It returns `True`
#   if the click counted, and `False` if it came too late.


def work(db, job, email, model, shop):
    order = model.read(email)
    total = order["pumps"] * shop.price()
    # safe to run again, because it has a key
    shop.charge(job, total, key=f"order-{job}")
    row = db.execute(
        """SELECT answer FROM questions
           WHERE job = ?""", (job,)).fetchone()
    if row is None:
        db.execute(
            """INSERT INTO questions (job, shown)
               VALUES (?, ?)""", (job, order["summary"]))
        return "waiting"
    if row[0] is None:
        return "waiting"
    if row[0] == "no":
        shop.refund(job, total)
        return "cancelled"
    pumps = order["pumps"]
    shop.ship(job, pumps, key=f"order-{job}")
    return "shipped"


def on_click(db, click):
    db.execute(
        "UPDATE questions SET answer = ? WHERE job = ?",
        (click["answer"], click["job"]))
    return True


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import json
import sqlite3

# ---- The chapter's functions ----


class Pause(Exception):
    """A question that has no answer yet."""


def once(db, job, name, do):
    """Runs do() and saves what it returns, under this name.

    The next time, it gives back what was saved, and doesn't run it.
    If do() raises anything, nothing is saved.
    """
    row = db.execute("SELECT value FROM results WHERE job = ? AND name = ?", (job, name)).fetchone()
    if row:
        return json.loads(row[0])
    value = do()
    db.execute("INSERT INTO results VALUES (?, ?, ?)", (job, name, json.dumps(value)))
    return value


def ask(db, job, shown):
    """Gives the answer to a question that showed exactly this.

    If there's no answer yet, it raises Pause. If the job's newest
    question showed something else, it asks a new one first.
    """
    text = json.dumps(shown, sort_keys=True)
    row = db.execute("SELECT id, shown, state, answer FROM questions WHERE job = ? ORDER BY id DESC LIMIT 1", (job,)).fetchone()
    if row and row[1] == text and row[2] == "answered":
        return row[3]
    if row and row[1] == text and row[2] == "waiting":
        raise Pause(row[0])
    db.execute("UPDATE questions SET state = 'withdrawn' WHERE job = ? AND state = 'waiting'", (job,))
    raise Pause(db.execute("INSERT INTO questions (job, shown) VALUES (?, ?)", (job, text)).lastrowid)


def answer(db, question, value, who):
    """Saves an answer, once. False means that the question is closed."""
    return db.execute("UPDATE questions SET state = 'answered', answer = ?, who = ? WHERE id = ? AND state = 'waiting'", (value, who, question)).rowcount == 1


# ---- A bad week ----
class Died(BaseException):
    """The worker's process is gone."""


class Model:
    def __init__(self, *readings):
        self.readings, self.reads = readings, 0

    def read(self, email):
        pumps = self.readings[min(self.reads, len(self.readings) - 1)]
        self.reads += 1
        return {"pumps": pumps, "summary": "A repeat order from a good customer"}


class Shop:
    """Charges cards and ships pumps. It forgets a key after 24 hours."""

    def __init__(self):
        self.hour, self.cost, self.keys = 0, 16, {}
        self.charged, self.shipped, self.refunded, self.dies = [], [], [], ""

    def price(self):
        return self.cost

    def do(self, what, list_, thing, key):
        if self.dies == "before " + what:
            self.dies = ""
            raise Died
        if (what, key) not in self.keys or self.hour - self.keys[what, key] >= 24:
            self.keys[what, key] = self.hour
            list_.append(thing)
        if self.dies == "after " + what:
            self.dies = ""
            raise Died

    def charge(self, job, amount, key):
        self.do("charge", self.charged, amount, key)

    def ship(self, job, pumps, key):
        self.do("ship", self.shipped, pumps, key)

    def refund(self, job, amount):
        self.refunded.append(amount)


def start(*readings):
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.execute("CREATE TABLE questions (id INTEGER PRIMARY KEY, job INT, shown TEXT, state TEXT DEFAULT 'waiting', answer TEXT, who TEXT)")
    db.execute("CREATE TABLE results (job INT, name TEXT, value TEXT, PRIMARY KEY (job, name))")
    return db, Model(*readings), Shop()


def go(db, model, shop, after=0):
    shop.hour += after
    try:
        return work(db, 5117, "Please send 40 of the P-400 pumps.", model, shop)
    except Died:
        return "died"
    except Pause:
        return "a Pause got out of work()"


def newest(db):
    row = db.execute("SELECT shown FROM questions ORDER BY id DESC LIMIT 1").fetchone()
    try:
        return json.loads(row[0])
    except (TypeError, ValueError):
        return row and row[0]


def click(db, question, value="yes", who="ana"):
    return on_click(db, {"question": question, "job": 5117, "answer": value, "who": who})


db, model, shop = start(40)
check("a new order", go(db, model, shop), "waiting")
check("what the person is shown", newest(db), {"pumps": 40, "total": 640})
check("nothing is charged before the answer", shop.charged, [])
check("the worker is woken for nothing", go(db, model, shop, after=1), "waiting")
check("and there's still one question", db.execute("SELECT COUNT(*) FROM questions").fetchone()[0], 1)
check("a yes counts", click(db, 1), True)
check("an ordinary night later", go(db, model, shop, after=20), "shipped")
check("charged and shipped", (shop.charged, shop.shipped), ([640], [40]))
check("who said yes", db.execute("SELECT who FROM questions").fetchone()[0], "ana")

db, model, shop = start(40)
go(db, model, shop)
click(db, 1)
go(db, model, shop, after=69)
check("asked on Friday, answered on Monday: charged and shipped", (shop.charged, shop.shipped), ([640], [40]))

db, model, shop = start(40, 400)
go(db, model, shop)
seen = newest(db)
click(db, 1)
go(db, model, shop, after=2)
check("the model would read 400 the second time: the person saw, and we shipped", (seen and seen.get("pumps") if isinstance(seen, dict) else seen, shop.shipped), (40, [40]))
check("it was only asked to read once", model.reads, 1)

db, model, shop = start(40)
go(db, model, shop)
shop.cost = 20
click(db, 1)
check("the price went up before the yes: it's", go(db, model, shop, after=2), "waiting")
check("with a new question", newest(db), {"pumps": 40, "total": 800})
check("and nothing has been charged", shop.charged, [])
check("another click on the old question", click(db, 1), False)
check("decides nothing", (go(db, model, shop, after=1), shop.charged), ("waiting", []))
check("a yes to the new one", click(db, 2), True)
check("and it goes out, at the price that was shown", (go(db, model, shop, after=1), shop.charged), ("shipped", [800]))

db, model, shop = start(40)
go(db, model, shop)
check("a no", click(db, 1, "no", "ben"), True)
check("and then a yes from another person, too late", click(db, 1, "yes", "ana"), False)
check("the order is", go(db, model, shop, after=2), "cancelled")
check("nothing was charged, and nothing paid back", (shop.charged, shop.refunded, shop.shipped), ([], [], []))
check("the records say", db.execute("SELECT answer, who FROM questions").fetchall(), [("no", "ben")])

db, model, shop = start(40)
go(db, model, shop)
click(db, 1)
shop.dies = "after charge"
check("the worker dies just after the charge", go(db, model, shop, after=2), "died")
check("a minute later, the next one finishes the job", go(db, model, shop), "shipped")
check("charged and shipped", (shop.charged, shop.shipped), ([640], [40]))

db, model, shop = start(40)
go(db, model, shop)
click(db, 1)
shop.dies = "before charge"
check("the worker dies after the yes, just before the charge", go(db, model, shop, after=2), "died")
check("nothing has been shipped without being charged", shop.shipped, [])
shop.cost = 20
check("a minute later, with a new price", go(db, model, shop), "shipped")
check("charged what the person saw, and shipped", (shop.charged, shop.shipped), ([640], [40]))

db, model, shop = start(40)
go(db, model, shop)
click(db, 1)
shop.dies = "before ship"
check("the warehouse is down when it's time to ship", go(db, model, shop, after=2), "died")
shop.cost = 20
check("it's back after the weekend, and there's a new price", go(db, model, shop, after=69), "shipped")
check("charged and shipped", (shop.charged, shop.shipped), ([640], [40]))
check("and the person was asked only once", db.execute("SELECT COUNT(*) FROM questions").fetchone()[0], 1)

db, model, shop = start(40)
go(db, model, shop)
click(db, 1)
shop.dies = "after ship"
go(db, model, shop, after=2)
go(db, model, shop)
check("the worker dies just after shipping: charged and shipped", (shop.charged, shop.shipped), ([640], [40]))
shop.cost = 20
check("a week later there's more news about the order, and it's still", go(db, model, shop, after=170), "shipped")
check("charged and shipped", (shop.charged, shop.shipped), ([640], [40]))
