# Exercise 15.4: Fix the pull request (about 30 minutes)
#
# These are the two tools from "Read this code". Fix what you found.
#
# `find_orders` gets one more input, `month=""`, like `"2026-03"`. It still shows 20
# orders at most, the newest first. When there are more, it adds a last line with how many
# there are in all, and says that `month` finds the others.
#
# `refund` always returns a sentence for the model:
#
# - If the order isn't this customer's, nothing is refunded, and the message has "no
#   order" in it. It doesn't let on that the order belongs to another customer.
# - If the reason isn't in `REASONS`, nothing is refunded. The message tells the model
#   to ask the customer, and it has none of the reasons in it.
# - Three functions below the line do the rest: `reserve`, `settle` and `ask_a_person`.
#   Read what each one says about itself. If a person has to decide, the message has the
#   number of the request in it, and doesn't mention the limit.
# - `bank.refund(order, cents, key)` returns `"paid"`, `"pending"` or `"failed"`. Record
#   that, and put the same word in the message.
# - If the bank call raises an error, you don't know whether the money went. Leave the
#   refund as it is, so that the next call asks again with the same key. The message has
#   "don't know" in it, and nothing from the error.

LIMIT = 200  # dollars
REASONS = ("damaged", "late", "wrong item", "changed mind")


def find_orders(db, customer, month=""):
    rows = db.execute(
        """SELECT id, day, item FROM orders
           WHERE customer = ? AND day LIKE ?
           ORDER BY day DESC""",
        (customer, month + "%")).fetchall()
    lines = [f"{id} {day} {item}"
             for id, day, item in rows[:20]]
    if len(rows) > 20:
        lines.append(f"These are the newest 20 of {len(rows)}. "
                     "To see others, give a month, like 2026-03.")
    return "\n".join(lines) or "There are no orders to show."


def refund(db, bank, customer, order, dollars, reason):
    mine = db.execute(
        "SELECT 1 FROM orders WHERE id = ? AND customer = ?",
        (order, customer)).fetchone()
    if mine is None:
        return ("Nothing was refunded. This customer has "
                f"no order {order}. Call find_orders.")
    if reason not in REASONS:
        return ("Nothing was refunded. That isn't one of our "
                "reasons. Ask the customer what happened.")
    cents = round(dollars * 100)
    key = reserve(db, order, cents)
    if key is None:
        number = ask_a_person(db, order, cents)
        return ("Nothing was refunded. A person has to decide, "
                f"and they have it as request {number}. Tell "
                "the customer. Your part is done.")
    try:
        answer = bank.refund(order, cents, key)
    except Exception:
        return ("The bank didn't answer, so we don't know "
                "whether the money went. Call refund once "
                "more, with the same order and amount.")
    settle(db, key, answer)
    return (f"The bank says {answer}: ${cents / 100:.2f} "
            f"for order {order}. Tell the customer that.")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import sqlite3

# ---- Three functions to use ----


def reserve(db, order, cents):
    """Writes the refund down before it's sent, and returns its key.

    Returns None if the order's refunds would come to more than
    LIMIT, if a person has the order already, or if the amount
    isn't above zero. If the same refund was sent before and the
    bank never answered, you get the same key again.
    """
    row = db.execute(
        """SELECT key FROM refunds WHERE order_id = ? AND cents = ?
           AND status = 'unknown'""", (order, cents)).fetchone()
    if row:
        return row[0]
    (count,) = db.execute(
        "SELECT COUNT(*) FROM refunds WHERE order_id = ?",
        (order,)).fetchone()
    key = f"{order}-{count + 1}"
    added = db.execute(
        """INSERT INTO refunds (key, order_id, cents, status)
           SELECT :key, :order, :cents, 'unknown'
           WHERE :cents > 0
             AND :cents + (SELECT COALESCE(SUM(cents), 0) FROM refunds
                           WHERE order_id = :order
                             AND status != 'failed') <= :most
             AND NOT EXISTS (SELECT 1 FROM requests
                             WHERE order_id = :order)""",
        {"key": key, "order": order, "cents": cents,
         "most": LIMIT * 100})
    return key if added.rowcount == 1 else None


def settle(db, key, status):
    """Records what the bank said: "paid", "pending" or "failed"."""
    db.execute("UPDATE refunds SET status = ? WHERE key = ?",
               (status, key))


def ask_a_person(db, order, cents):
    """Opens a request, and returns its number.

    An order has one request. Ask again, and you get the same number.
    """
    db.execute("""INSERT OR IGNORE INTO requests (order_id, cents)
                  VALUES (?, ?)""", (order, cents))
    return db.execute("SELECT id FROM requests WHERE order_id = ?",
                      (order,)).fetchone()[0]


# ---- A bad day ----
class Bank:
    """It pays once for each key. Without a key, it pays every time."""

    def __init__(self, *script):
        self.script, self.seen, self.sent, self.calls = list(script), {}, [], 0

    def refund(self, order, cents, key=None):
        self.calls += 1
        what = self.script.pop(0) if self.script else "paid"
        if what == "lost on the way there":
            raise TimeoutError("refunds-db.internal:5432 user=refunds password=hunter2")
        if key is not None and key in self.seen:
            answer = self.seen[key]
        else:
            answer = "paid" if what == "lost on the way back" else what
            self.seen[key] = answer
            if answer != "failed":
                self.sent.append((order, cents))
        if what == "lost on the way back":
            raise TimeoutError("refunds-db.internal:5432 user=refunds password=hunter2")
        return answer


def shop():
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, customer TEXT, day TEXT, item TEXT)")
    db.execute("CREATE TABLE refunds (key TEXT UNIQUE, order_id INTEGER, cents INTEGER, status TEXT)")
    db.execute("CREATE TABLE requests (id INTEGER PRIMARY KEY, order_id INTEGER UNIQUE, cents INTEGER)")
    db.execute("INSERT INTO requests VALUES (640, 1, 90000)")
    db.executemany("INSERT INTO orders VALUES (?, ?, ?, ?)", [(7731, "Ana", "2026-05-02", "kettle"), (8102, "Ana", "2026-06-09", "desk"), (9001, "Ben", "2026-06-11", "sofa")])
    db.executemany("INSERT INTO orders VALUES (?, 'Cho', ?, 'gloves')", [(100 + n, f"2026-{1 + n // 9:02}-{1 + 3 * (n % 9):02}") for n in range(47)])
    db.executemany("INSERT INTO orders VALUES (?, 'Dee', ?, 'paper')", [(300 + n, f"2026-04-{1 + n:02}") for n in range(20)])
    return db


def statuses(db):
    return [row[0] for row in db.execute("SELECT status FROM refunds ORDER BY rowid")]


db = shop()
lines = find_orders(db, "Dee").split("\n")
check("20 orders: the first line and the number of lines", (lines[0], len(lines)), ("319 2026-04-20 paper", 20))
lines = find_orders(db, "Cho").split("\n")
check("47 orders: it shows the newest 20 and one line more", (lines[0], lines[19][:3], len(lines)), ("146 2026-06-04 gloves", "127", 21))
check("the last line says how many there are, and how to see the others", "47" in lines[-1] and "month" in lines[-1].lower(), True)
lines = find_orders(db, "Cho", month="2026-01").split("\n")
check("and it works: the orders from January", (len(lines), lines[-1]), (9, "100 2026-01-01 gloves"))
check("another customer's orders stay out of it", "sofa" in find_orders(db, "Ana", month="2026-06"), False)

db, bank = shop(), Bank()
said = refund(db, bank, "Ana", 7731, 19.99, "damaged")
check("a small refund: the bank sent", bank.sent, [(7731, 1999)])
check("the message has the bank's word in it", "paid" in str(said).lower(), True)
check("and it's in the table", db.execute("SELECT order_id, cents, status FROM refunds").fetchall(), [(7731, 1999, "paid")])

db, bank = shop(), Bank()
said = refund(db, bank, "Ana", 9001, 20, "damaged")
check("another customer's order: the bank sent", bank.sent, [])
check("the message has 'no order' in it", "no order" in said.lower(), True)
check("and it's the same as for an order that doesn't exist", said.replace("9001", "9999"), refund(db, bank, "Ana", 9999, 20, "damaged"))
refund(db, bank, "Ana", 9001, 480, "damaged")
check("and a person doesn't get a request for a stranger's order", db.execute("SELECT COUNT(*) FROM requests WHERE order_id != 1").fetchone()[0], 0)

db, bank = shop(), Bank()
said = refund(db, bank, "Ana", 7731, 20, "broken in the post").lower()
check("a reason that isn't on the list: the bank sent", bank.sent, [])
check("the model is told to ask the customer", "ask" in said and "customer" in said, True)
check("and it isn't given a reason to copy", [r for r in REASONS if r in said], [])

db, bank = shop(), Bank()
said = [refund(db, bank, "Ana", 8102, dollars, "damaged") for dollars in (480, 200, 200, 80)]
check("$480, and then in pieces: the bank sent", bank.sent, [])
check("a person has it, once, with the whole amount", db.execute("SELECT id, order_id, cents FROM requests WHERE order_id != 1").fetchall(), [(641, 8102, 48000)])
check("each message has the request's number", ["641" in text for text in said], [True] * 4)
check("and doesn't mention the limit", ["200" in text for text in said], [False] * 4)

db, bank = shop(), Bank()
for dollars in (150, 50, 30):
    refund(db, bank, "Ana", 8102, dollars, "late")
check("$150, $50 and then $30 on one order: the bank sent", bank.sent, [(8102, 15000), (8102, 5000)])
refund(db, bank, "Ana", 7731, 30, "late")
check("another order has a limit of its own", bank.sent[-1], (7731, 3000))

db, bank = shop(), Bank()
for dollars in (-300, 480):
    refund(db, bank, "Ana", 8102, dollars, "late")
check("minus $300, and then $480: the bank sent", bank.sent, [])

for word in ("pending", "failed"):
    db, bank = shop(), Bank(word)
    said = refund(db, bank, "Ana", 7731, 49.90, "late").lower()
    check(f"the bank says {word}: so does the message", word in said and "paid" not in said, True)
    check("and so does the table", statuses(db), [word])

db, bank = shop(), Bank("failed")
refund(db, bank, "Ana", 8102, 200, "late")
refund(db, bank, "Ana", 8102, 200, "late")
check("it failed, and the next try works: the bank sent", bank.sent, [(8102, 20000)])

for how in ("lost on the way there", "lost on the way back"):
    db, bank = shop(), Bank(how)
    said = refund(db, bank, "Ana", 8102, 120, "late")
    check(f"no answer ({how}): the message has \"don't know\" in it", "don't know" in said.lower().replace("’", "'"), True)
    check("and nothing from the error", [w for w in ("hunter2", "Timeout", "internal") if w in said], [])
    check("the table doesn't claim to know either", statuses(db), ["unknown"])
    check("one call to the tool is one call to the bank", bank.calls, 1)
    refund(db, bank, "Ana", 8102, 120, "late")
    check("the model asks again: the bank sent it", bank.sent, [(8102, 12000)])
    check("and now the table knows", statuses(db), ["paid"])
    refund(db, bank, "Ana", 8102, 120, "late")
    check("another $120 is a new refund, over the limit, so the bank still sent", bank.sent, [(8102, 12000)])
