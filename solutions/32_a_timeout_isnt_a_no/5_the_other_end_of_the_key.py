# Exercise 32.5: The other end of the key (about 30 minutes)
#
# Now you're the payment API. Write `pay`, so that a key pays once, however often it's
# sent and however close together.
#
# The table is `requests`, with the columns `key` (the primary key), `account`, `amount`,
# `state` and `answer`. `send(account, amount)` moves the money and returns the payment's
# ID. It can take a minute. It raises `Refused` if the money can't be sent, and then
# nothing has moved.
#
# `pay` returns a state and an answer:
#
# - *A new key:* write it down with the state `started`, and only then call `send`. Save
#   and return `("paid", the ID)`, or `("refused", the error's text)`.
# - *A key that you've seen, with the same account and amount:* return the state and the
#   answer that are saved. Never send again. While the first request is still busy, that's
#   `("started", None)`.
# - *A key that you've seen, with another account or amount:* return `("mismatch",
#   None)`, and change nothing.
# - *Any other error from `send`:* you don't know whether the money moved. Leave the row
#   at `started`, and let the error through.
#
# Each query commits by itself. Another request with the same key can come in between any
# two of them.


class Refused(Exception):
    pass


def pay(db, key, account, amount, send):
    new = db.execute("""
        INSERT INTO requests (key, account, amount, state)
        VALUES (?, ?, ?, 'started')
        ON CONFLICT (key) DO NOTHING
    """, (key, account, amount)).rowcount == 1
    if not new:
        *asked, state, answer = db.execute("""
            SELECT account, amount, state, answer
            FROM requests WHERE key = ?""", (key,)).fetchone()
        if asked != [account, amount]:
            return ("mismatch", None)
        return (state, answer)
    try:
        result = ("paid", send(account, amount))
    except Refused as error:
        result = ("refused", str(error))
    db.execute("""
        UPDATE requests SET state = ?, answer = ?
        WHERE key = ?""", (*result, key))
    return result


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import sqlite3


class Busy(sqlite3.Connection):
    """After our first SELECT, `meanwhile` runs: that's another request coming in."""

    meanwhile = None

    def execute(self, sql, values=()):
        cursor, first = super().execute(sql, values), sql.split()[0].upper()
        if first == "BEGIN":
            self.meanwhile = None  # it has locked the table, so the other one has to wait
        if first != "SELECT" or self.meanwhile is None:
            return cursor
        rows, go, self.meanwhile = cursor.fetchall(), self.meanwhile, None
        go()
        return type("Rows", (), {"fetchone": lambda _: rows[0] if rows else None, "fetchall": lambda _: rows, "__iter__": lambda _: iter(rows)})()


def shop():
    db = sqlite3.connect(":memory:", isolation_level=None, factory=Busy)
    db.execute("CREATE TABLE requests (key TEXT PRIMARY KEY, account TEXT, amount INTEGER, state TEXT, answer TEXT)")
    sent = []

    def send(account, amount):
        sent.append((account, amount))
        return f"payment {len(sent)}"

    return db, sent, send


def row(db, key):
    return db.execute("SELECT account, amount, state, answer FROM requests WHERE key = ?", (key,)).fetchone()


db, sent, send = shop()
check("the first request", pay(db, "a", "ACC-52", 240, send), ("paid", "payment 1"))
check("the same one again", pay(db, "a", "ACC-52", 240, send), ("paid", "payment 1"))
check("another key", pay(db, "b", "ACC-52", 240, send), ("paid", "payment 2"))
check("the first key, for the third time", pay(db, "a", "ACC-52", 240, send), ("paid", "payment 1"))
check("money has moved this many times", len(sent), 2)
check("the same key, with another amount", pay(db, "a", "ACC-52", 24, send), ("mismatch", None))
check("the same key, with another account", pay(db, "a", "ACC-99", 240, send), ("mismatch", None))
check("and the row is still what it was", row(db, "a"), ("ACC-52", 240, "paid", "payment 1"))

db, sent, send = shop()
during = []


def slow(account, amount):
    during.append(pay(db, "a", account, amount, send))  # the customer's code has given up waiting, and asks again
    during.append(pay(db, "a", account, 24, send))
    return send(account, amount)


check("a slow one", pay(db, "a", "ACC-52", 240, slow), ("paid", "payment 1"))
check("asked again while it was running, and then with another amount", during, [("started", None), ("mismatch", None)])
check("money has moved this many times", len(sent), 1)

db, sent, send = shop()
other = []
db.meanwhile = lambda: other.append(pay(db, "a", "ACC-52", 240, send))
try:
    pay(db, "a", "ACC-52", 240, send)
except sqlite3.IntegrityError:
    check("two requests in the same moment: ours should get an answer, and it got", "an error from the database", "an answer")
db.meanwhile = None
check("two requests in the same moment: money has moved this many times", len(sent), 1)

db, sent, send = shop()


def refuses(account, amount):
    raise Refused("the account is closed")


check("a no", pay(db, "a", "ACC-52", 240, refuses), ("refused", "the account is closed"))
check("the same one again gets the same no", pay(db, "a", "ACC-52", 240, send), ("refused", "the account is closed"))
check("and nothing has moved", sent, [])


def breaks(account, amount):
    send(account, amount)
    raise ConnectionError("the bank hung up")


db, sent, send = shop()
try:
    got = pay(db, "a", "ACC-52", 240, breaks)
except ConnectionError:
    got = "the error"
check("the bank hung up halfway: we let through", got, "the error")
check("asking again doesn't send it again", pay(db, "a", "ACC-52", 240, send), ("started", None))
check("money has moved this many times", len(sent), 1)
