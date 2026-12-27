# Exercise 15.2: Cancelled, it said (about 10 minutes)
#
# A customer cancels an order, the tool says that it's cancelled, and the next day the
# parcel arrives. The `UPDATE` is right: it only touches an order that's still `open`. But
# the tool never looks at whether it did anything.
#
# `cancel` returns two things, `(changed, message)`:
#
# - `changed` is `True` only if this call cancelled the order.
# - If the order was in another state, the message has the order's number and its state
#   in it, whatever that state is called.
# - If there's no such order, the message has "no order" in it.
# - When nothing was changed, the message starts with "Nothing was changed".


def cancel(db, order):
    changed = db.execute(
        """UPDATE orders SET state = 'cancelled'
           WHERE id = ? AND state = 'open'""", (order,)).rowcount
    if changed:
        return True, f"Order {order} is cancelled."
    row = db.execute("SELECT state FROM orders WHERE id = ?",
                     (order,)).fetchone()
    if row is None:
        return False, (f"Nothing was changed. There's no order "
                       f"{order}. Call find_orders.")
    return False, (f"Nothing was changed. Order {order} is "
                   f"{row[0]}, so it can't be cancelled now.")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import sqlite3


def shop():
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, state TEXT)")
    db.executemany("INSERT INTO orders VALUES (?, ?)", [(11, "shipped"), (12, "open"), (13, "cancelled"), (14, "held at customs"), (15, "open")])
    return db


def states(db):
    return dict(db.execute("SELECT id, state FROM orders ORDER BY id"))


def look(answer):
    """The answer in two pieces, whatever came back."""
    return answer if isinstance(answer, tuple) and len(answer) == 2 else (answer, "")


before = states(shop())
db = shop()
changed, said = look(cancel(db, 12))
check("an open order: changed", changed, True)
check("the message has its number", "12" in said, True)
check("and it doesn't say that nothing was changed", "nothing was changed" in said.lower(), False)
check("only that order is different now", states(db), {**before, 12: "cancelled"})

for order, state in ((11, "shipped"), (13, "cancelled"), (14, "held at customs")):
    db = shop()
    changed, said = look(cancel(db, order))
    check(f"an order that's {state}: changed", changed, False)
    check("the message starts with", said[:19], "Nothing was changed")
    check("it has the number and the state in it", str(order) in said and state in said, True)
    check("and no order is different", states(db), before)

db = shop()
changed, said = look(cancel(db, 99))
check("an order that doesn't exist: changed", changed, False)
check("the message starts with", said[:19], "Nothing was changed")
check("and it says", "no order" in said.lower(), True)

db = shop()
check("cancelled twice: the first call, and then the second", (look(cancel(db, 15))[0], look(cancel(db, 15))[0]), (True, False))
