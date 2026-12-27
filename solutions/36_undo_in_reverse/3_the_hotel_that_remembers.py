# Exercise 36.3: The hotel that remembers (about 20 minutes)
#
# Now you're the hotel, or any service that other teams book from. Write its two
# functions, so that a cancel wins even if it arrives before its booking.
#
# `bookings` has a `key`, which is unique, and a `state`: `booked` or `cancelled`. `hotel`
# has one row, and `free` is how many rooms are left. There's always room in these checks.
#
# - `book(db, key)` books a room and takes one off `free`. If the key is already there,
#   booked or cancelled, it changes nothing. It returns `True` if the key has a room, and
#   `False` if it was cancelled.
# - `cancel(db, key)` gives the room back, if there was one. If there wasn't, it still
#   leaves a row that says `cancelled`, so that a late booking is refused.
#
# Both may be called twice. And another request can get in between any two of your
# queries, so don't look first and change afterwards.


def book(db, key):
    new = db.execute("""
        INSERT INTO bookings VALUES (?, 'booked')
        ON CONFLICT (key) DO NOTHING""", (key,)).rowcount
    if new:
        db.execute("UPDATE hotel SET free = free - 1")
    row = db.execute("SELECT state FROM bookings WHERE key = ?",
                     (key,)).fetchone()
    return row[0] == "booked"


def cancel(db, key):
    db.execute("""
        INSERT INTO bookings VALUES (?, 'cancelled')
        ON CONFLICT (key) DO NOTHING""", (key,))
    freed = db.execute("""
        UPDATE bookings SET state = 'cancelled'
        WHERE key = ? AND state = 'booked'""", (key,)).rowcount
    if freed:
        db.execute("UPDATE hotel SET free = free + 1")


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
    """Lets another request in, straight after our query number `after`."""

    after, other = 0, None

    def execute(self, sql, values=()):
        cursor = super().execute(sql, values)
        if sql.split()[0].upper() == "BEGIN":
            self.after = 0  # the table is locked, so the other one has to wait
        if self.after:
            self.after -= 1
            if not self.after:
                rows = cursor.fetchall()
                count = cursor.rowcount
                self.other(self)
                return type("Rows", (), {"rowcount": count, "fetchone": lambda _: rows[0] if rows else None, "fetchall": lambda _: rows, "__iter__": lambda _: iter(rows)})()
        return cursor


def hotel():
    db = sqlite3.connect(":memory:", isolation_level=None, factory=Busy)
    db.execute("CREATE TABLE bookings (key TEXT PRIMARY KEY, state TEXT)")
    db.execute("CREATE TABLE hotel (free INTEGER)")
    db.execute("INSERT INTO hotel VALUES (10)")
    return db


def now(db, key):
    row = db.execute("SELECT state FROM bookings WHERE key = ?", (key,)).fetchone()
    return (row and row[0], db.execute("SELECT free FROM hotel").fetchone()[0])


db = hotel()
check("a booking gets a room", book(db, "T-1"), True)
check("and there's one room less", now(db, "T-1"), ("booked", 9))
check("the same booking again", (book(db, "T-1"), now(db, "T-1")), (True, ("booked", 9)))
book(db, "T-2")
cancel(db, "T-1")
check("a cancel gives the room back", now(db, "T-1"), ("cancelled", 9))
cancel(db, "T-1")
check("a second cancel doesn't give back another", now(db, "T-1"), ("cancelled", 9))
check("and the other booking is still there", now(db, "T-2"), ("booked", 9))
check("a booking that's sent again after its cancel is refused", (book(db, "T-1"), now(db, "T-1")), (False, ("cancelled", 9)))

db = hotel()
cancel(db, "T-3")
check("a cancel that arrives first", now(db, "T-3"), ("cancelled", 10))
check("the late booking is refused", (book(db, "T-3"), now(db, "T-3")), (False, ("cancelled", 10)))

for after in (1, 2, 3):
    db = hotel()
    db.after, db.other = after, lambda db: book(db, "T-4")
    cancel(db, "T-4")
    db.after = 0
    book(db, "T-4")
    check(f"the booking lands after query {after} of the cancel", now(db, "T-4"), ("cancelled", 10))

for after in (1, 2, 3):
    db = hotel()
    db.after, db.other = after, lambda db: book(db, "T-5")
    try:
        book(db, "T-5")
    except sqlite3.IntegrityError:
        print("your INSERT ran into the other one")
    db.after = 0
    check(f"the same booking twice at once, after query {after}", now(db, "T-5"), ("booked", 9))
