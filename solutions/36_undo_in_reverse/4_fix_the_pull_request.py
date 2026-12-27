# Exercise 36.4: Fix the pull request (about 30 minutes)
#
# This is the code from "Read this code". Below the line is a bad week.
#
# The trip's state and its list of undos are in the database now, and these functions are
# ready to use:
#
# - `note(db, trip, key, now)` writes down that `key` may have to be cancelled.
# - `open_keys(db, trip)` gives `(key, asked_at)` for each one that isn't closed yet,
#   newest first.
# - `close(db, key)` takes a key off the list.
# - `set_trip(db, trip, state)`.
#
# `api.book(key)` raises `SoldOut` for a clear no, and `TimeoutError` when there's no
# answer. After a timeout, a booking can still arrive up to `LATEST` seconds (an hour)
# after you asked for it. `api.cancel(key)` returns `"cancelled"` or `"nothing here"`, and
# raises `ConnectionError` when the supplier is down. The hotel takes its fee from the
# trip's budget, so the budget goes back last, when nothing else is open.
#
# A sweeper calls `undo_trip` every ten minutes for each trip that isn't `booked` or
# `undone`. So one pass is enough, and what's still open can wait for the next.
#
# The traveller gets one message: `"Booked"` when the whole trip is, or `"Cancelled"` when
# everything has been undone.

STEPS = ("budget", "flight", "hotel", "car")


def book_trip(db, trip, api, clock):
    try:
        for step in STEPS:
            key = f"{trip}/{step}"
            note(db, trip, key, clock.now())
            api.book(key)
    except Exception as error:
        print("failed:", trip, error)
        if isinstance(error, SoldOut):
            close(db, key)  # a clear no, so nothing will come
        set_trip(db, trip, "undoing")
        undo_trip(db, trip, api, clock)
        return
    set_trip(db, trip, "booked")
    api.tell(trip, "Booked")


def undo_trip(db, trip, api, clock):
    """For a trip that a dead worker left halfway."""
    for key, asked_at in open_keys(db, trip):
        others = len(open_keys(db, trip)) > 1
        if key.endswith("/budget") and others:
            break
        try:
            answer = api.cancel(key)
        except ConnectionError:
            continue
        too_late = clock.now() - asked_at > LATEST
        if answer == "cancelled" or too_late:
            close(db, key)
    if not open_keys(db, trip):
        set_trip(db, trip, "undone")
        api.tell(trip, "Cancelled")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import sqlite3

LATEST = 3600


class SoldOut(Exception):
    """A clear no. Nothing was booked, and nothing will be."""


# ---- The functions that are ready to use ----
def note(db, trip, key, now):
    """Writes down that this may have to be cancelled. A second time changes nothing."""
    db.execute("INSERT INTO undo (trip, key, asked_at) VALUES (?, ?, ?) ON CONFLICT (key) DO NOTHING", (trip, key, now))


def open_keys(db, trip):
    """What still has to be cancelled, as (key, asked_at), newest first."""
    return db.execute("SELECT key, asked_at FROM undo WHERE trip = ? AND open = 1 ORDER BY n DESC", (trip,)).fetchall()


def close(db, key):
    """There's nothing left to do for this one."""
    db.execute("UPDATE undo SET open = 0 WHERE key = ?", (key,))


def set_trip(db, trip, state):
    db.execute("UPDATE trips SET state = ? WHERE trip = ?", (state, trip))


# ---- A bad week ----
class Died(BaseException):
    """The worker's process is gone."""


class Clock:
    t = 0

    def now(self):
        return self.t


class Api:
    def __init__(self, clock, down=None, dies="", **how):
        self.clock, self.how, self.down, self.dies = clock, how, down or {}, dies
        self.live, self.coming, self.told, self.log, self.unpaid = [], [], [], [], []

    def arrive(self):
        for at, key in list(self.coming):
            if at <= self.clock.t:
                self.coming.remove((at, key))
                self.live.append(key)

    def book(self, key):
        step, now = key.split("/")[1], self.clock.t
        how = self.how.get(step, "fine")
        if how == "sold out":
            raise SoldOut(step)
        if how == "strange":
            raise RuntimeError("an error that your code has never seen")
        if isinstance(how, int):  # it arrives this many seconds later
            self.coming.append((now + how, key))
        elif how != "lost":
            self.live.append(key)
        if self.dies == step:
            self.dies = ""
            raise Died
        if how != "fine":
            self.clock.t += 30
            raise TimeoutError(f"no answer from the {step}")

    def cancel(self, key):
        self.arrive()
        step = key.split("/")[1]
        if self.clock.t < self.down.get(step, 0):
            raise ConnectionError(f"the {step} is down")
        if key not in self.live:
            return "nothing here"
        if step == "hotel" and key.split("/")[0] + "/budget" not in self.live:
            self.unpaid.append(key)
        self.live.remove(key)
        self.log.append(step)
        if self.dies == "cancel " + step:
            self.dies = ""
            raise Died
        return "cancelled"

    def tell(self, trip, text):
        self.told.append((trip, text))


def week(**about):
    db, clock = sqlite3.connect(":memory:", isolation_level=None), Clock()
    db.execute("CREATE TABLE trips (trip TEXT PRIMARY KEY, state TEXT)")
    db.execute("CREATE TABLE undo (n INTEGER PRIMARY KEY, trip TEXT, key TEXT UNIQUE, asked_at INTEGER, open INTEGER DEFAULT 1)")
    return db, clock, Api(clock, **about)


def safely(what, *values):
    try:
        what(*values)
    except Died:
        pass
    except Exception as error:
        print("your code stopped with", repr(error))


def start(db, clock, api, trip="T-1"):
    db.execute("INSERT INTO trips VALUES (?, 'booking')", (trip,))
    safely(book_trip, db, trip, api, clock)


def sweep(db, clock, api, hours=3.0):
    end = clock.t + hours * 3600
    while clock.t < end:
        clock.t += 600
        api.arrive()
        for (trip,) in db.execute("SELECT trip FROM trips WHERE state NOT IN ('booked', 'undone')").fetchall():
            safely(undo_trip, db, trip, api, clock)


def state(db, trip="T-1"):
    return db.execute("SELECT state FROM trips WHERE trip = ?", (trip,)).fetchone()[0]


ALL = [f"T-1/{step}" for step in ("budget", "flight", "hotel", "car")]

db, clock, api = week()
start(db, clock, api)
check("a quiet day: the trip is", state(db), "booked")
check("the suppliers have", api.live, ALL)
check("the traveller has heard", api.told, [("T-1", "Booked")])
sweep(db, clock, api)
check("three hours later they still have", api.live, ALL)

db, clock, api = week(car="sold out")
start(db, clock, api)
check("the car is sold out: undone in this order", api.log, ["hotel", "flight", "budget"])
check("a clear no needs no second look, so the trip is", state(db), "undone")
check("the hotel's fee was paid from the budget, so unpaid is", api.unpaid, [])
check("the traveller has heard", api.told, [("T-1", "Cancelled")])

for step in ("flight", "hotel", "car"):
    db, clock, api = week(**{step: "worked"})
    start(db, clock, api)
    sweep(db, clock, api)
    check(f"no answer from the {step}, though it was booked: left behind", (api.live, state(db)), ([], "undone"))

for late in (900, 3500):
    db, clock, api = week(hotel=late)
    start(db, clock, api)
    check(f"the hotel books the room {late} seconds later: until then, the traveller has heard", api.told, [])
    check("and the budget is still held", "T-1/budget" in api.live, True)
    sweep(db, clock, api)
    check("after three hours, left behind and unpaid", (api.live, api.unpaid), ([], []))
    check("the traveller has heard, once", (state(db), api.told), ("undone", [("T-1", "Cancelled")]))

db, clock, api = week(hotel="lost")
start(db, clock, api)
sweep(db, clock, api)
check("a request that never arrives: the trip is closed in the end", (state(db), api.live), ("undone", []))

db, clock, api = week(car="sold out", down={"hotel": 1800})
start(db, clock, api)
check("the hotel can't be cancelled for half an hour: the flight is, straight away", api.log, ["flight"])
check("the budget is still held, and the traveller has heard", ("T-1/budget" in api.live, api.told), (True, []))
sweep(db, clock, api)
check("in the end", (state(db), api.live, api.unpaid), ("undone", [], []))

for step in ("flight", "hotel", "car"):
    db, clock, api = week(dies=step)
    start(db, clock, api)
    sweep(db, clock, api)
    check(f"the worker dies as it books the {step}: left behind", (state(db), api.live), ("undone", []))

db, clock, api = week(car="sold out", dies="cancel hotel")
start(db, clock, api)
sweep(db, clock, api)
check("the worker dies while it's undoing: left behind", (state(db), api.live), ("undone", []))
check("the traveller has heard", api.told, [("T-1", "Cancelled")])

db, clock, api = week(car="strange")
start(db, clock, api)
sweep(db, clock, api)
check("an error that's new to you: left behind", (state(db), api.live), ("undone", []))

db, clock, api = week()
start(db, clock, api)
api.how["car"] = "sold out"
start(db, clock, api, "T-2")
sweep(db, clock, api)
check("two trips, and only the second one fails", (state(db), state(db, "T-2"), api.live), ("booked", "undone", ALL))
