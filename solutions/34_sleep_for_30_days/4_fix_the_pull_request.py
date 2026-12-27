# Exercise 34.4: Fix the pull request (about 30 minutes)
#
# These are the reminders from "Read this code". The checks run them through deploys,
# crashes, slow mornings and customers who answer.
#
# Keep `ask` and `main` with these names and arguments. `main` is started again after
# every deploy, and it runs until it's stopped. The rest is yours to change.
#
# - `ask` writes to a customer and starts a wait of 30 days. When it's over, the
#   customer gets one reminder, unless the document has come.
# - The model writes the reminder when it's sent, and not 30 days before.
# - Every letter gets read, however long a run takes and however long the service was
#   down.
# - A reminder only goes out when all the mail up to the customer's deadline has been
#   read.
#
# What you have:
#
# - The table `waits` has a row for each `claim`, which can only be in there once. Its
#   columns are `due` and `done`, which starts at 0, and the old `days_left` and `letter`.
#   The table `arrived` has a `claim` for each document that has come.
# - `read_until(db)` is the time up to which the mail has been read, and
#   `set_read_until(db, time)` changes it.
# - `inbox.between(start, end)` gives you the letters that came after `start`, up to and
#   including `end`. `model.which_claim(letter)` takes a while, and the clock moves on.
# - `mail.send(claim, letter, key)` ignores a key that it has seen before.
# - `clock.now()` and `clock.sleep(seconds)` work in seconds. Look at the mail once an
#   hour.

from uuid import uuid4

DAY, HOUR = 86_400, 3_600


def ask(db, model, mail, clock, claim):
    letter = model.write(claim, "ask for the document")
    mail.send(claim, letter, key=f"ask-{claim}")
    db.execute(
        """INSERT OR IGNORE INTO waits (claim, due)
           VALUES (?, ?)""",
        (claim, clock.now() + 30 * DAY))


def read_letters(db, model, inbox, clock):
    now = clock.now()
    for letter in inbox.between(read_until(db), now):
        claim = model.which_claim(letter)
        db.execute(
            "INSERT OR IGNORE INTO arrived VALUES (?)",
            (claim,))
    set_read_until(db, now)


def remind(db, model, mail):
    rows = db.execute("""SELECT claim FROM waits
                         WHERE done = 0 AND due <= ?
                         ORDER BY due""",
                      (read_until(db),)).fetchall()
    for (claim,) in rows:
        came = db.execute(
            "SELECT 1 FROM arrived WHERE claim = ?",
            (claim,)).fetchone()
        if not came:
            letter = model.write(claim, "remind them")
            mail.send(claim, letter, key=f"remind-{claim}")
        db.execute(
            "UPDATE waits SET done = 1 WHERE claim = ?",
            (claim,))


def main(db, model, mail, inbox, clock):
    while True:
        read_letters(db, model, inbox, clock)
        remind(db, model, mail)
        clock.sleep(HOUR)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import sqlite3


def read_until(db):
    return db.execute("SELECT at FROM marks").fetchone()[0]


def set_read_until(db, time):
    db.execute("UPDATE marks SET at = ?", (time,))


# ---- A bad month ----
class Stopped(BaseException):
    """A deploy, or a crash. The process is gone."""


class Clock:
    def __init__(self):
        self.t, self.stop_at = 0, None

    def now(self):
        return self.t

    def sleep(self, seconds):
        self.t += seconds
        if self.stop_at is not None and self.t >= self.stop_at:
            raise Stopped


class Mail:
    def __init__(self, clock):
        self.clock, self.keys, self.got, self.crash_after, self.crash_before = clock, set(), [], None, None

    def send(self, claim, letter, key):
        if self.crash_before == claim:
            self.crash_before = None
            raise Stopped
        if key not in self.keys:
            self.keys.add(key)
            self.got.append((claim, letter, self.clock.t))
        if self.crash_after is not None:
            self.crash_after -= 1
            if self.crash_after == 0:
                self.crash_after = None
                raise Stopped


class Inbox:
    def __init__(self):
        self.letters = []

    def between(self, start, end):
        return [claim for at, claim in sorted(self.letters) if start < at <= end]


class Model:
    def __init__(self, clock):
        self.clock, self.seconds, self.read, self.crash_at = clock, 6, [], None

    def which_claim(self, letter):
        self.clock.sleep(self.seconds)
        if self.crash_at == letter:
            self.crash_at = None
            raise Stopped
        self.read.append(letter)
        return letter

    def write(self, claim, what):
        return f"{what}, written on day {self.clock.t // 86_400}"


class Month:
    def __init__(self):
        self.db = sqlite3.connect(":memory:", isolation_level=None)
        self.db.execute("CREATE TABLE waits (claim INTEGER PRIMARY KEY, due INTEGER, done INTEGER DEFAULT 0, days_left INTEGER, letter TEXT)")
        self.db.execute("CREATE TABLE arrived (claim INTEGER PRIMARY KEY)")
        self.db.execute("CREATE TABLE marks (at INTEGER)")
        self.db.execute("INSERT INTO marks VALUES (0)")
        self.clock = Clock()
        self.mail, self.inbox, self.model = Mail(self.clock), Inbox(), Model(self.clock)

    def ask(self, *claims):
        for claim in claims:
            ask(self.db, self.model, self.mail, self.clock, claim)

    def run(self, until, deploys=()):
        """Runs main until this day. After each deploy or crash, it starts again."""
        for stop in (*[day for day in deploys if day < until], until):
            self.clock.stop_at = stop * 86_400
            while self.clock.t < self.clock.stop_at:
                try:
                    main(self.db, self.model, self.mail, self.inbox, self.clock)
                except Stopped:
                    self.clock.t += 1

    def down(self, days):
        self.clock.t += round(days * 86_400)

    def reminders(self):
        return [(claim, at // 86_400) for claim, letter, at in self.mail.got if letter.startswith("remind")]


m = Month()
m.ask(812)
m.run(29.9)
check("on day 29, nobody has been reminded", m.reminders(), [])
m.run(40)
check("on day 30, one reminder", m.reminders(), [(812, 30)])
check("and the model wrote it then", m.mail.got[-1][1], "remind them, written on day 30")

m = Month()
m.ask(812)
m.run(40, deploys=[3, 7, 10, 14, 17, 21, 24, 28, 31, 35, 38])
check("with two deploys a week, it still comes on day", m.reminders(), [(812, 30)])

m = Month()
m.ask(812)
m.run(10)
m.down(5)
m.run(40)
check("the service was down for five days in the middle, and it comes on day", m.reminders(), [(812, 30)])

m = Month()
m.ask(812)
m.run(29)
m.down(4)
m.run(40)
check("it was down on day 30, so it comes when it's back", m.reminders(), [(812, 33)])

m = Month()
m.ask(812, 813)
m.inbox.letters = [(12 * 86_400 + 5_000, 812)]
m.run(40)
check("812 answered on day 12, so only 813 is reminded", m.reminders(), [(813, 30)])

m = Month()
m.model.seconds = 60
m.inbox.letters = [(n * 60, 1_000 + n) for n in range(1, 24 * 60 + 1)]
m.run(4)
check("a day with a letter every minute, and a minute to read each: letters never read", 24 * 60 - len(set(m.model.read)), 0)

m = Month()
m.ask(812)
m.run(20)
m.inbox.letters = [(20.5 * 86_400, 812)]
m.down(2)
m.run(40)
check("the answer came while the service was down", m.reminders(), [])

m = Month()
m.ask(812, 813)
m.run(29)
m.inbox.letters = [(29 * 86_400 + 60 * n, 5_000 + n) for n in range(1, 1_201)] + [(29.9 * 86_400, 812)]
m.model.seconds = 200
m.run(40)
check("the mail is two days behind, and 812's answer is in the pile", [claim for claim, _ in m.reminders()], [813])

m = Month()
m.ask(812)
m.run(29)
m.down(3)
m.inbox.letters = [(29.5 * 86_400, 812)]
m.run(40)
check("it answered on day 29, and the service was down until day 32", m.reminders(), [])

m = Month()
m.ask(1, 2, 3, 4)
m.run(29)
m.mail.crash_after = 2
m.run(40)
check("a crash after the second of four reminders: each gets one", sorted(claim for claim, _ in m.reminders()), [1, 2, 3, 4])

m = Month()
m.ask(1, 2, 3, 4)
m.run(29)
m.mail.crash_before = 3
m.run(40)
check("a crash just before the third is sent: each gets one", sorted(claim for claim, _ in m.reminders()), [1, 2, 3, 4])

m = Month()
m.inbox.letters = [(3_000 + n, n) for n in range(1, 11)]
m.model.crash_at = 6
m.ask(6, 9, 11)
m.run(40)
check("a crash in the middle of the mail: letters never read", sorted(set(range(1, 11)) - set(m.model.read)), [])
check("and only the one who didn't write is reminded", [claim for claim, _ in m.reminders()], [11])

m = Month()
m.ask(812)
m.run(3)
m.ask(813)
m.run(50)
check("two customers, three days apart", m.reminders(), [(812, 30), (813, 33)])
passes = m.db.execute("SELECT at FROM marks").fetchone()[0]
check("it still looks at the mail every hour or so", m.clock.t - passes <= 7_300, True)
