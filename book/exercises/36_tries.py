"""Answers to chapter 36's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 36 tries them all."""

# ---- Exercise 1
for n in (0, 5, 60, 95, 609, 24 * 60, 48 * 60, -1):
    wrong(1, f"{n} minutes", ("LOOK_AGAIN = 12 * 60", f"LOOK_AGAIN = {n}"))
for n in (610, 700, 1439):
    right(1, f"{n} minutes", ("LOOK_AGAIN = 12 * 60", f"LOOK_AGAIN = {n}"))

# ---- Exercise 2
SWAP = ("            undo.append(key)\n            api.book(key)", "            api.book(key)\n            undo.append(key)")
GUARD = "            try:\n                api.cancel(key)\n            except NotFound:\n                pass\n"
wrong(2, "still after", SWAP)
wrong(2, "no guard", (GUARD, "            api.cancel(key)\n"))
wrong(2, "hides every error", ("except NotFound:\n                pass", "except Exception:\n                pass"))
wrong(2, "a bare except", ("except NotFound:\n                pass", "except:\n                pass"))
wrong(2, "forwards", ("in reversed(undo)", "in undo"))
wrong(2, "stops at the first NotFound", ("except NotFound:\n                pass", "except NotFound:\n                break"))
wrong(2, "one try round the whole loop", ("        for key in reversed(undo):\n" + GUARD, "        try:\n            for key in reversed(undo):\n                api.cancel(key)\n        except NotFound:\n            pass\n"))
wrong(2, "adds it only after a timeout, and forgets the list's order", ("            undo.append(key)\n            api.book(key)", "            try:\n                api.book(key)\n            except TimeoutError:\n                undo.insert(0, key)\n                raise\n            undo.append(key)"))
wrong(2, "returns None", ("        return False\n", ""))
wrong(2, "every step is on the list, and NotFound gets out", ("    undo = []\n", "    undo = [f\"{trip}/{s}\" for s in STEPS]\n"), (GUARD, "            api.cancel(key)\n"), ("            undo.append(key)\n", ""))
wrong(2, "every step is on the list twice", ("    undo = []\n", "    undo = [f\"{trip}/{s}\" for s in STEPS]\n"), ("                pass", "                return True"))
right(2, "every step is on the list from the start", ("    undo = []\n", "    undo = [f\"{trip}/{s}\" for s in STEPS]\n"), ("            undo.append(key)\n", ""))
right(2, "only after a timeout, and in order", ("            undo.append(key)\n            api.book(key)", "            try:\n                api.book(key)\n            except TimeoutError:\n                undo.append(key)\n                raise\n            undo.append(key)"), (GUARD, "            api.cancel(key)\n"))
right(2, "suppress, and pop", whole=answer(2).split("def book_trip")[0] + '''def book_trip(trip, api):
    from contextlib import suppress
    undo = []
    for step in STEPS:
        undo.append(f"{trip}/{step}")
        try:
            api.book(undo[-1])
        except Exception:
            while undo:
                with suppress(NotFound):
                    api.cancel(undo.pop())
            return False
    return True
''')

# ---- Exercise 3
MARK = answer(3)[answer(3).index("def cancel"):]
BOOK = answer(3)[:answer(3).index("def cancel")]
wrong(3, "cancel leaves no mark", ("""    db.execute(\"\"\"
        INSERT INTO bookings VALUES (?, 'cancelled')
        ON CONFLICT (key) DO NOTHING\"\"\", (key,))
""", ""))
wrong(3, "cancel deletes the row", whole=BOOK + '''def cancel(db, key):
    if db.execute("DELETE FROM bookings WHERE key = ?", (key,)).rowcount:
        db.execute("UPDATE hotel SET free = free + 1")
''')
wrong(3, "the change first, and then the mark", whole=BOOK + '''def cancel(db, key):
    freed = db.execute("UPDATE bookings SET state = 'cancelled' WHERE key = ? AND state = 'booked'", (key,)).rowcount
    if freed:
        db.execute("UPDATE hotel SET free = free + 1")
    else:
        db.execute("INSERT INTO bookings VALUES (?, 'cancelled') ON CONFLICT (key) DO NOTHING", (key,))
''')
wrong(3, "overwrites, and gives a room back every time", whole=BOOK + '''def cancel(db, key):
    db.execute("INSERT INTO bookings VALUES (?, 'cancelled') ON CONFLICT (key) DO UPDATE SET state = 'cancelled'", (key,))
    db.execute("UPDATE hotel SET free = free + 1")
''')
wrong(3, "overwrites, and never gives a room back", whole=BOOK + '''def cancel(db, key):
    db.execute("INSERT INTO bookings VALUES (?, 'cancelled') ON CONFLICT (key) DO UPDATE SET state = 'cancelled'", (key,))
''')
wrong(3, "looks first", whole=BOOK + '''def cancel(db, key):
    row = db.execute("SELECT state FROM bookings WHERE key = ?", (key,)).fetchone()
    if row is None:
        db.execute("INSERT INTO bookings VALUES (?, 'cancelled') ON CONFLICT (key) DO NOTHING", (key,))
    elif row[0] == "booked":
        db.execute("UPDATE bookings SET state = 'cancelled' WHERE key = ?", (key,))
        db.execute("UPDATE hotel SET free = free + 1")
''')
wrong(3, "cancels every booking", (" AND state = 'booked'", ""))
wrong(3, "no key in the UPDATE", ("WHERE key = ? AND state = 'booked'\"\"\", (key,)", "WHERE state = 'booked'\"\"\""))
wrong(3, "book: OR REPLACE", ("        INSERT INTO bookings VALUES (?, 'booked')\n        ON CONFLICT (key) DO NOTHING", "        INSERT OR REPLACE INTO bookings VALUES (?, 'booked')"))
wrong(3, "book: always takes a room", ("    if new:\n        db.execute(\"UPDATE hotel SET free = free - 1\")", "    db.execute(\"UPDATE hotel SET free = free - 1\")"))
wrong(3, "book: says whether it's new", ("return row[0] == \"booked\"", "return bool(new)"))
wrong(3, "book: always True", ("return row[0] == \"booked\"", "return True"))
wrong(3, "book: looks first", whole='''def book(db, key):
    row = db.execute("SELECT state FROM bookings WHERE key = ?", (key,)).fetchone()
    if row:
        return row[0] == "booked"
    db.execute("INSERT OR IGNORE INTO bookings VALUES (?, 'booked')", (key,))
    db.execute("UPDATE hotel SET free = free - 1")
    return True


''' + MARK)
right(3, "a transaction", whole='''def book(db, key):
    db.execute("BEGIN IMMEDIATE")
    row = db.execute("SELECT state FROM bookings WHERE key = ?", (key,)).fetchone()
    if row is None:
        db.execute("INSERT INTO bookings VALUES (?, 'booked')", (key,))
        db.execute("UPDATE hotel SET free = free - 1")
    db.execute("COMMIT")
    return row is None or row[0] == "booked"


def cancel(db, key):
    db.execute("BEGIN IMMEDIATE")
    row = db.execute("SELECT state FROM bookings WHERE key = ?", (key,)).fetchone()
    if row is None:
        db.execute("INSERT INTO bookings VALUES (?, 'cancelled')", (key,))
    elif row[0] == "booked":
        db.execute("UPDATE bookings SET state = 'cancelled' WHERE key = ?", (key,))
        db.execute("UPDATE hotel SET free = free + 1")
    db.execute("COMMIT")
''')
right(3, "INSERT OR IGNORE, in lower case", ("        INSERT INTO bookings VALUES (?, 'cancelled')\n        ON CONFLICT (key) DO NOTHING", "        insert or ignore into bookings values (?, 'cancelled')"))
right(3, "RETURNING", ("AND state = 'booked'\"\"\", (key,)).rowcount", "AND state = 'booked' RETURNING key\"\"\", (key,)).fetchone()"))

# ---- Exercise 4
wrong(4, "the note comes after", ("            note(db, trip, key, clock.now())\n            api.book(key)", "            api.book(key)\n            note(db, trip, key, clock.now())"))
wrong(4, "believes 'nothing here'", ('if answer == "cancelled" or too_late:', "if True:"))
wrong(4, "never gives up looking", (' or too_late:', ':'))
wrong(4, "gives up looking after ten minutes", ("> LATEST", "> 600"))
wrong(4, "gives up looking after a minute less than an hour", ("> LATEST", "> 3000"))
wrong(4, "oldest first", ("in open_keys(db, trip):\n        others", "in reversed(open_keys(db, trip)):\n        others"))
wrong(4, "the budget goes back early", ('        if key.endswith("/budget") and others:\n            break\n', ""))
wrong(4, "a supplier that's down stops the pass", ("            continue\n", "            break\n"))
wrong(4, "a supplier that's down gets out", ("except ConnectionError:\n            continue", "except KeyError:\n            continue"))
wrong(4, "a supplier that's down is forgotten", ("            continue\n", "            answer = \"cancelled\"\n"))
wrong(4, "a sold-out car waits for an hour", ("        if isinstance(error, SoldOut):\n            close(db, key)  # a clear no, so nothing will come\n", ""))
wrong(4, "every failure is a clear no", ("        if isinstance(error, SoldOut):\n            close(db, key)", "        if True:\n            close(db, key)"))
END = ('        set_trip(db, trip, "undone")\n        api.tell(trip, "Cancelled")', '        set_trip(db, trip, "undone")')
wrong(4, "says so too early", END, ('        set_trip(db, trip, "undoing")\n', '        set_trip(db, trip, "undoing")\n        api.tell(trip, "Cancelled")\n'))
wrong(4, "never says so", END)
wrong(4, "says so at every pass", ('    if not open_keys(db, trip):\n        set_trip(db, trip, "undone")\n        api.tell(trip, "Cancelled")', '    if not open_keys(db, trip):\n        set_trip(db, trip, "undone")\n    api.tell(trip, "Cancelled")'))
wrong(4, "says so for each step", ("            api.book(key)\n", "            api.book(key)\n            api.tell(trip, f\"Your {step} is booked\")\n"))
wrong(4, "always undone", ('    if not open_keys(db, trip):\n        set_trip(db, trip, "undone")\n        api.tell(trip, "Cancelled")', '    set_trip(db, trip, "undone")\n    api.tell(trip, "Cancelled")'))
wrong(4, "only catches what it knows", ("except Exception as error:\n        print", "except (SoldOut, TimeoutError) as error:\n        return print"))
wrong(4, "the trip stays booked", ('        undo_trip(db, trip, api, clock)\n        return\n', '        undo_trip(db, trip, api, clock)\n'))
wrong(4, "the sweeper does nothing", ("    for key, asked_at in open_keys(db, trip):", "    for key, asked_at in []:"))
wrong(4, "forgets the trip's name", ("open_keys(db, trip):\n        others", "db.execute(\"SELECT key, asked_at FROM undo WHERE open = 1 ORDER BY n DESC\").fetchall():\n        others"))
wrong(4, "the sweeper sleeps in a loop on the first key", ("        except ConnectionError:\n            continue", "        except ConnectionError:\n            return"))
right(4, "leaves the first pass to the sweeper after a timeout", ('        undo_trip(db, trip, api, clock)\n        return\n', '        if isinstance(error, SoldOut):\n            undo_trip(db, trip, api, clock)\n        return\n'))
right(4, "two excepts", ("    except Exception as error:\n        print(\"failed:\", trip, error)\n        if isinstance(error, SoldOut):\n            close(db, key)  # a clear no, so nothing will come\n", "    except (SoldOut, Exception) as error:\n        if type(error) is SoldOut:\n            close(db, key)\n"))
right(4, "takes the budget out of the loop", whole=answer(4)[:answer(4).index("def undo_trip")] + '''def undo_trip(db, trip, api, clock):
    def attempt(key, asked_at):
        try:
            if api.cancel(key) == "cancelled" or clock.now() > asked_at + LATEST:
                close(db, key)
        except ConnectionError:
            pass

    for key, asked_at in open_keys(db, trip):
        if "budget" not in key:
            attempt(key, asked_at)
    left = open_keys(db, trip)
    if len(left) == 1 and "budget" in left[0][0]:
        attempt(*left[0])
    if not open_keys(db, trip):
        set_trip(db, trip, "undone")
        api.tell(trip, "Cancelled")
''')

# ---- Exercise 5
wrong(5, "writes 'started' after the step", ('            self.log.append(("started", name))\n            try:\n                do()', '            try:\n                do()\n                self.log.append(("started", name))'))
wrong(5, "undoes only what was done", ('("started", name) in self.log', '("done", name) in self.log'))
wrong(5, "undoes forwards", ("reversed(self.steps)", "self.steps"))
wrong(5, "never writes 'failed'", ('                self.log.append(("failed", name))\n', ""))
wrong(5, "never writes 'done'", ('            self.log.append(("done", name))\n', ""))
wrong(5, "never writes 'undone'", ('            self.log.append(("undone", name))\n', ""))
wrong(5, "writes 'undone' before the undo", ('            try:\n                undo()\n            except Exception:\n                return "stuck"\n            self.log.append(("undone", name))', '            self.log.append(("undone", name))\n            try:\n                undo()\n            except Exception:\n                return "stuck"'))
wrong(5, "writes 'done' before the step", ('            try:\n                do()\n', '            self.log.append(("done", name))\n            try:\n                do()\n'))
wrong(5, "goes on past an undo that fails", ('                return "stuck"', '                continue'))
wrong(5, "stops and says undone", ('                return "stuck"', '                return "undone"'))
wrong(5, "undoes what was never started", ("            if not started or (\"undone\", name) in self.log:", "            if (\"undone\", name) in self.log:"))
wrong(5, "catches the crash too", ("            except Exception:\n                self.log.append((\"failed\", name))", "            except BaseException:\n                self.log.append((\"failed\", name))"))
wrong(5, "goes forward after a failure", ('        if not any(what == "failed" for what, _ in self.log):\n            if self.forward():\n                return "done"', '        if self.forward():\n            return "done"'))
wrong(5, "the steps are shared by every saga", ("        self.steps = []\n", ""), ("class Saga:\n", "class Saga:\n    steps = []\n"))
wrong(5, "keeps its log in memory", ("        self.log = log\n", "        self.log = list(log)\n"))
wrong(5, "a crash means going back", ('        if not any(what == "failed" for what, _ in self.log):', '        if not self.log:'))
right(5, "strings, and a set", whole='''class Saga:
    def __init__(self, log):
        self.log, self.steps = log, {}

    def add(self, name, do, undo):
        self.steps[name] = (do, undo)

    def run(self):
        for name, (do, _) in self.steps.items():
            if "failed" in self.log:
                break
            if f"+{name}" in self.log:
                continue
            self.log.append(f"?{name}")
            try:
                do()
                self.log.append(f"+{name}")
            except Exception:
                self.log.append("failed")
        if "failed" not in self.log:
            return "done"
        for name in list(self.steps)[::-1]:
            if f"?{name}" in self.log and f"-{name}" not in self.log:
                try:
                    self.steps[name][1]()
                except Exception:
                    return "stuck"
                self.log.append(f"-{name}")
        return "undone"
''')
right(5, "dicts in the log", ('("started", name)', '{"started": name}'), ('("done", name)', '{"done": name}'), ('("failed", name)', '{"failed": name}'), ('("undone", name)', '{"undone": name}'), ('any(what == "failed" for what, _ in self.log)', 'any("failed" in entry for entry in self.log)'))
right(5, "a started step that isn't written twice", ('            self.log.append(("started", name))\n', '            if ("started", name) not in self.log:\n                self.log.append(("started", name))\n'))
