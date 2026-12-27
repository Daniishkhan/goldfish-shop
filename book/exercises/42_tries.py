"""Answers to chapter 42's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 42 tries them all."""

# ---- Exercise 1
for keep in (0, 96, 1079, 2001, 12960, 99999):
    wrong(1, f"keeps {keep}", ("KEEP = 1200", f"KEEP = {keep}"))
for keep in (1080, 1500, 2000):
    right(1, f"keeps {keep}", ("KEEP = 1200", f"KEEP = {keep}"))

# ---- Exercise 2
wrong(2, "keeps old words from a late worker", ('    if attempt < old["attempt"]:\n        return\n', ""))
wrong(2, "a new attempt adds", ('    if attempt > old["attempt"]:\n        old = {"text": ""}\n', ""))
wrong(2, "a late one replaces", ('    if attempt < old["attempt"]:\n        return\n    if attempt > old["attempt"]:', '    if attempt != old["attempt"]:'))
wrong(2, "ignores the same attempt", ("if attempt < old", "if attempt <= old"))
wrong(2, "clears the whole page", ('        old = {"text": ""}\n', '        page.clear()\n        old = {"text": ""}\n'))
wrong(2, "drops the first words of the new attempt", ('        old = {"text": ""}\n', '        page[step] = {"attempt": attempt, "text": ""}\n        return\n'))
wrong(2, "skips words that are there already", ('    page[step] = {', '    if event["text"] and event["text"] in old["text"]:\n        return\n    page[step] = {'))
wrong(2, "keeps the number of the first attempt", ('page[step] = {"attempt": attempt,', 'page[step] = {"attempt": page.get(step, {"attempt": attempt})["attempt"],'))
wrong(2, "only looks for attempt 2", ('if attempt > old["attempt"]:', 'if attempt == 2 and old["attempt"] == 1:'))
wrong(2, "nothing for an empty text", ('    old = page', '    if not event["text"]:\n        return\n    old = page'))
wrong(2, "forgets the attempt", ('{"attempt": attempt,\n                  "text": old', '{"text": old'))
wrong(2, "one attempt for the whole page", whole='''def add(page: dict, event: dict) -> None:
    newest = max([e["attempt"] for e in page.values()], default=0)
    if event["attempt"] < newest:
        return
    old = page.get(event["step"], {"attempt": 0, "text": ""})
    text = old["text"] if old["attempt"] == event["attempt"] else ""
    page[event["step"]] = {"attempt": event["attempt"], "text": text + event["text"]}
''')
right(2, "with a tuple of cases", whole='''def add(page, event):
    now = page.setdefault(event["step"], {"attempt": 0, "text": ""})
    if event["attempt"] > now["attempt"]:
        now.update(attempt=event["attempt"], text="")
    if event["attempt"] == now["attempt"]:
        now["text"] += event["text"]
''')
right(2, "no old one at all", whole='''def add(page, event):
    step, n = event["step"], event["attempt"]
    if step not in page or page[step]["attempt"] < n:
        page[step] = {"attempt": n, "text": event["text"]}
    elif page[step]["attempt"] == n:
        page[step] = {"attempt": n, "text": page[step]["text"] + event["text"]}
''')
right(2, "max", whole='''def add(page, event):
    old = page.get(event["step"], {"attempt": 0, "text": ""})
    best = max(old["attempt"], event["attempt"])
    text = old["text"] if old["attempt"] == best else ""
    text += event["text"] if event["attempt"] == best else ""
    page[event["step"]] = {"attempt": best, "text": text}
''')

# ---- Exercise 3
AFTER = answer(3)[answer(3).index("def events_after"):]
SAVE = answer(3)[:answer(3).index("def events_after")]
wrong(3, "looks at last, then changes it", whole='''def save_event(db, run, kind, data):
    n = db.execute("SELECT last FROM runs WHERE id = ?", (run,)).fetchone()[0] + 1
    with db:
        db.execute("UPDATE runs SET last = ? WHERE id = ?", (n, run))
        db.execute("INSERT INTO events VALUES (?, ?, ?, ?)", (run, n, kind, data))
    return n


''' + AFTER)
wrong(3, "max(n) + 1, in two queries", whole='''def save_event(db, run, kind, data):
    n = db.execute("SELECT coalesce(max(n), 0) + 1 FROM events WHERE run = ?", (run,)).fetchone()[0]
    with db:
        db.execute("UPDATE runs SET last = ? WHERE id = ?", (n, run))
        db.execute("INSERT INTO events VALUES (?, ?, ?, ?)", (run, n, kind, data))
    return n


''' + AFTER)
wrong(3, "changes last, then looks at it after a commit", whole='''def save_event(db, run, kind, data):
    db.execute("UPDATE runs SET last = last + 1 WHERE id = ?", (run,))
    db.commit()
    n = db.execute("SELECT last FROM runs WHERE id = ?", (run,)).fetchone()[0]
    db.execute("INSERT INTO events VALUES (?, ?, ?, ?)", (run, n, kind, data))
    db.commit()
    return n


''' + AFTER)
wrong(3, "no commit", ("    with db:\n", "    if True:\n"))
wrong(3, "commits the number first", ("(run,)).fetchall()\n        db.execute(\"INSERT", "(run,)).fetchall()\n        db.commit()\n        db.execute(\"INSERT"))
wrong(3, "one counter for all runs", ("            WHERE id = ? RETURNING last\"\"\", (run,))", "            RETURNING last\"\"\")"), ("[(n,)] =", "(n,), *_ ="))
wrong(3, "swallows the error", ("    with db:", "    try:\n      with db:"), ("(run, n, kind, data))\n", "(run, n, kind, data))\n    except Exception:\n        db.rollback()\n        return None\n"))
wrong(3, "never says None", ("return rows if len(rows) == last - n else None", "return rows"))
wrong(3, "None when there's nothing", ("return rows if len(rows) == last - n else None", "return rows or None"))
wrong(3, "from n on", ("AND n > ?", "AND n >= ?"))
wrong(3, "no order", ("ORDER BY n\"", "ORDER BY data\""))
wrong(3, "newest first", ("ORDER BY n\"", "ORDER BY n DESC\""))
wrong(3, "looks only whether the first one is there", ("return rows if len(rows) == last - n else None", "return None if rows and rows[0][0] != n + 1 else rows"))
wrong(3, "forgets a number that's too high", ("return rows if len(rows) == last - n else None", "return None if len(rows) < last - n else rows"))
wrong(3, "every run's events", ("WHERE run = ? AND n > ?", "WHERE ? AND n > ?"))
wrong(3, "from the oldest", whole=SAVE + '''def events_after(db, run, n):
    rows = db.execute("SELECT n, kind, data FROM events WHERE run = ? AND n > ? ORDER BY n", (run, n)).fetchall()
    oldest = db.execute("SELECT min(n) FROM events WHERE run = ?", (run,)).fetchone()[0]
    return None if oldest and n < oldest - 1 else rows
''')
right(3, "begin immediate, and then a SELECT", whole='''def save_event(db, run, kind, data):
    db.execute("begin immediate")
    try:
        n = db.execute("select last from runs where id = ?", (run,)).fetchone()[0] + 1
        db.execute("insert into events (run, n, kind, data) values (?, ?, ?, ?)", (run, n, kind, data))
        db.execute("update runs set last = ? where id = ?", (n, run))
    except Exception:
        db.rollback()
        raise
    db.commit()
    return n


''' + AFTER)
right(3, "UPDATE, then a SELECT in the same transaction", whole='''def save_event(db, run, kind, data):
    with db:
        db.execute("UPDATE runs SET last = last + 1 WHERE id = ?", (run,))
        n = db.execute("SELECT last FROM runs WHERE id = ?", (run,)).fetchone()[0]
        db.execute("INSERT INTO events VALUES (?, ?, ?, ?)", (run, n, kind, data))
        return n


''' + AFTER)
right(3, "compares the numbers themselves", whole=SAVE + '''def events_after(db, run, n):
    last = db.execute("select last from runs where id = ?", (run,)).fetchone()[0]
    if n > last:
        return None
    rows = list(db.execute("select n, kind, data from events where run = ? and n > ? order by n", (run, n)))
    return rows if [r[0] for r in rows] == list(range(n + 1, last + 1)) else None
''')

# ---- Exercise 4: each fault of the pull request, put back into the answer, and some more
P = "    with db.begin() as tx:\n"
wrong(4, "a number from the shared counter", ("tx.next_number(run)        #", "db.next_id()  #"))
wrong(4, "a shared number, before the transaction", (P, "    n = db.next_id()\n" + P), ("        n = tx.next_number(run)        # so this comes last\n", ""))
wrong(4, "tells first", (P, "    wake.tell(run)\n" + P), ("kind, data)\n    wake.tell(run)\n", "kind, data)\n"))
wrong(4, "tells inside the transaction", ("kind, data)\n    wake.tell(run)\n", "kind, data)\n        wake.tell(run)\n"))
wrong(4, "never tells", ("kind, data)\n    wake.tell(run)\n", "kind, data)\n"))
wrong(4, "the draft in a transaction of its own", ("        n = tx.next_number(run)        # so this comes last\n", "    with db.begin() as tx:\n        n = tx.next_number(run)\n"), ("            tx.save_draft(run, draft)  # it can be long\n", "            tx.save_draft(run, draft)\n        tx.add(run, tx.next_number(run), kind, 'draft')\n"))
wrong(4, "no draft", ("            tx.save_draft(run, draft)  # it can be long\n", "            pass\n"))
wrong(4, "nobody asks whose run it is", ("    if db.owner(run) != user:\n        raise PermissionError(run)\n", ""))
wrong(4, "looks, and then listens", ("    waiting = wake.listen(run)\n    while True:\n", "    waiting = None\n    while True:\n"), ("        if waiting.get(15)", "        waiting = waiting or wake.listen(run)\n        if waiting.get(15)"))
wrong(4, "trusts what it was told", whole=answer(4)[:answer(4).index("def watch")] + '''def watch(db, wake, user, run, seen):
    if db.owner(run) != user:
        raise PermissionError(run)
    waiting = wake.listen(run)
    if seen < db.oldest(run) - 1:
        seen, state = db.state(run)
        yield seen, "state", state
    for n, kind, data in db.events_after(run, seen):
        seen = n
        yield n, kind, data
        if kind == "done":
            return
    while True:
        news = waiting.get(15)
        if news is None:
            yield None, "ping", db.newest(run)
            continue
        for n, kind, data in db.events_after(run, seen):
            seen = n
            yield n, kind, data
            if kind == "done":
                return
''')
wrong(4, "a ping with a number", ('yield None, "ping", db.newest(run)', 'yield seen, "ping", db.newest(run)'))
wrong(4, "a ping that uses a number up", ('yield None, "ping", db.newest(run)', 'yield db.next_id(), "ping", db.newest(run)'))
wrong(4, "a ping that says nothing", ('"ping", db.newest(run)', '"ping", None'))
wrong(4, "no pings", ('        if waiting.get(15) is None:\n            yield None, "ping", db.newest(run)\n', "        waiting.get(15)\n"))
wrong(4, "a ping after every wait", ('        if waiting.get(15) is None:\n            yield None, "ping", db.newest(run)\n', '        waiting.get(15)\n        yield None, "ping", db.newest(run)\n'))
wrong(4, "a ping every minute", ("waiting.get(15)", "waiting.get(60)"))
wrong(4, "deleted events, and it says nothing", ("        if seen < db.oldest(run) - 1:\n            seen, state = db.state(run)\n            yield seen, \"state\", state\n", ""))
wrong(4, "a state for a page that missed nothing", ("db.oldest(run) - 1:", "db.oldest(run):"))
wrong(4, "a state, and then everything again", ("seen, state = db.state(run)", "at, state = db.state(run)"), ('yield seen, "state", state', 'yield at, "state", state\n            seen = db.oldest(run) - 1'))
wrong(4, "it forgets what it has given", ("            seen = n\n", ""))
wrong(4, "an old done doesn't end it", ('            if kind == "done":\n                return\n', ""))
wrong(4, "ends before it gives the last one", ('            yield n, kind, data\n            if kind == "done":\n                return\n', '            if kind == "done":\n                return\n            yield n, kind, data\n'))
right(4, "takes the number first, and keeps the lock longer", ("        n = tx.next_number(run)        # so this comes last\n", ""), (P, P + "        n = tx.next_number(run)\n"))
right(4, "the state only when it connects", ("    while True:\n        if seen < db.oldest(run) - 1:\n            seen, state = db.state(run)\n            yield seen, \"state\", state\n", "    if db.oldest(run) > seen + 1:\n        seen, state = db.state(run)\n        yield (seen, \"state\", state)\n    while True:\n"))
right(4, "an if and an else", ('        if waiting.get(15) is None:\n            yield None, "ping", db.newest(run)\n', '        woken = waiting.get(15)\n        if not woken:\n            yield (None, "ping", db.newest(run))\n'))

# ---- Exercise 5
wrong(5, "doesn't note the time", ("    def receive(self, n, kind, data, now):\n        self.heard = now\n", "    def receive(self, n, kind, data, now):\n"))
wrong(5, "notes the time only for new events", ("    def receive(self, n, kind, data, now):\n        self.heard = now\n", "    def receive(self, n, kind, data, now):\n"), ("        self.seen = n\n        if kind", "        self.seen, self.heard = n, now\n        if kind"))
wrong(5, "a new connection isn't a sign of life", ("    def opened(self, now):\n        self.heard = now\n", "    def opened(self, now):\n        pass\n"))
wrong(5, "a new connection starts from nothing", ("    def opened(self, now):\n        self.heard = now\n", "    def opened(self, now):\n        self.heard, self.seen, self.lines = now, 0, []\n"))
wrong(5, "dead at 45", ("> 45", ">= 45"))
wrong(5, "dead after a minute", ("> 45", "> 60"))
wrong(5, "a ping is always fine", ("return data <= self.seen", "return True"))
wrong(5, "a ping moves the page on", ("            return data <= self.seen\n", "            self.seen = max(self.seen, data)\n            return True\n"))
wrong(5, "a ping has to match, and it's the wrong way round", ("return data <= self.seen", "return data > self.seen"))
wrong(5, "shows an event twice", ("        if n <= self.seen:\n            return True\n", ""))
wrong(5, "an old event is an error", ("        if n <= self.seen:\n            return True\n", "        if n <= self.seen:\n            return False\n"))
wrong(5, "doesn't see a hole", ("        if n > self.seen + 1:\n            return False\n", ""))
wrong(5, "sees the hole, and moves on", ("        if n > self.seen + 1:\n            return False\n", "        if n > self.seen + 1:\n            self.seen = n\n            return False\n"))
wrong(5, "sees the hole, and shows the event", ("        if n > self.seen + 1:\n            return False\n", "        if n > self.seen + 1:\n            self.lines.append(data)\n            return False\n"))
wrong(5, "a state only if it's newer", ('        if kind == "state":\n', '        if kind == "state" and n <= self.seen:\n            return True\n        if kind == "state":\n'))
wrong(5, "a state adds lines", ('self.lines = list(data["lines"])', 'self.lines += data["lines"]'))
wrong(5, "a state shares its list", ('list(data["lines"])', 'data["lines"]'))
wrong(5, "a state forgets the question", ('            self.question = data["question"]\n', ""))
wrong(5, "a state keeps the number", ('            self.seen = n\n            self.lines', '            self.lines'))
wrong(5, "an answer doesn't close the question", ('        elif kind == "answered":\n            self.question = None\n', ""))
wrong(5, "an unknown kind isn't counted", ("        self.seen = n\n        if kind == \"step\":", "        if kind not in (\"step\", \"question\", \"answered\"):\n            return True\n        self.seen = n\n        if kind == \"step\":"))
wrong(5, "every kind is a line", ('        if kind == "step":\n            self.lines.append(data)\n        elif', '        self.lines.append(data)\n        if'))
RECEIVE = answer(5)[:answer(5).index("    def receive")]
right(5, "a match", whole=RECEIVE + '''    def receive(self, n, kind, data, now):
        self.opened(now)
        match kind:
            case "ping":
                return not data > self.seen
            case "state":
                self.seen, self.lines, self.question = n, [*data["lines"]], data["question"]
                return True
        if n != self.seen + 1:
            return n <= self.seen
        self.seen += 1
        match kind:
            case "step":
                self.lines = [*self.lines, data]
            case "question":
                self.question = data
            case "answered":
                self.question = None
        return True
''')
right(5, "the number last", ("        self.seen = n\n        if kind == \"step\":", "        if kind == \"step\":"), ("            self.question = None\n        return True", "            self.question = None\n        self.seen = n\n        return True"))
right(5, "with a dict", whole=RECEIVE + '''    def receive(self, n, kind, data, now):
        self.heard = now
        if kind == "ping":
            return self.seen >= data
        if kind == "state":
            self.seen, self.lines, self.question = n, data["lines"][:], data["question"]
        elif n > self.seen + 1:
            return False
        elif n == self.seen + 1:
            self.seen = n
            {"step": lambda: self.lines.append(data),
             "question": lambda: setattr(self, "question", data),
             "answered": lambda: setattr(self, "question", None)}.get(kind, lambda: None)()
        return True
''')
