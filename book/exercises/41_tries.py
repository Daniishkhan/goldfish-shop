"""Answers to chapter 41's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 41 tries them all."""

# ---- Exercise 1
for n in (1_000_000, 900_000, 750_000, 710_000, 500_000, 300_000, 0, 1):
    wrong(1, f"a limit of {n:,}", ("OUR_LIMIT = 680_000", f"OUR_LIMIT = {n}"))
for n in (700_000, 690_000, 650_000):
    right(1, f"a limit of {n:,}", ("OUR_LIMIT = 680_000", f"OUR_LIMIT = {n}"))

# ---- Exercise 2
TOP = "def take(db, tokens, now):\n"
END = "    return max(0, -level / rate)\n"
LOOK = '    level, size, rate, at = db.execute("SELECT level, size, rate, at FROM bucket").fetchone()\n    level = min(size, level + (now - at) * rate) - tokens\n'
wrong(2, "looks, and writes in one line", whole=TOP + LOOK + '    db.execute("UPDATE bucket SET level = :l, at = :n", {"l": level, "n": now})\n' + END)
wrong(2, "takes in the UPDATE, but refills from an old look", whole=TOP + LOOK + '    db.execute("UPDATE bucket SET level = ? - ?, at = ?", (level + tokens, tokens, now))\n' + END)
wrong(2, "no refill", ("level + (:now - at) * rate", "level"))
wrong(2, "no maximum", ("min(size, level + (:now - at) * rate)", "level + (:now - at) * rate"))
wrong(2, "doesn't move the clock", (",\n            at = :now", ""))
wrong(2, "the maximum comes last", ("SET level = min(size, level + (:now - at) * rate)\n                    - :tokens", "SET level = min(size, level + (:now - at) * rate - :tokens)"))
wrong(2, "never below zero", ("SET level = min(size, level + (:now - at) * rate)\n                    - :tokens", "SET level = max(0, min(size, level + (:now - at) * rate) - :tokens)"))
wrong(2, "waits in tokens", ("-level / rate", "-level"))
wrong(2, "a negative wait", ("max(0, -level / rate)", "-level / rate"))
wrong(2, "a UPDATE that takes, and a look at the wait before it", whole=TOP + LOOK + '    db.execute("UPDATE bucket SET level = min(size, level + (:now - at) * rate) - :t, at = :now", {"now": now, "t": tokens})\n' + END)
right(2, "a lock around both", whole=TOP + '    db.execute("BEGIN IMMEDIATE")\n' + LOOK + '    db.execute("UPDATE bucket SET level = ?, at = ?", (level, now))\n    db.execute("COMMIT")\n' + END)
right(2, "an update first, and then a look", whole=TOP + '    db.execute("begin immediate")\n    db.execute("update bucket set level = min(size, level + (? - at) * rate) - ?, at = ?", (now, tokens, now))\n    level, rate = db.execute("select level, rate from bucket").fetchone()\n    db.execute("commit")\n' + END)
right(2, "tries again if the row has changed", whole=TOP + '    while True:\n        was, size, rate, at = db.execute("SELECT level, size, rate, at FROM bucket").fetchone()\n        level = min(size, was + (now - at) * rate) - tokens\n        if db.execute("UPDATE bucket SET level = ?, at = ? WHERE level = ? AND at = ?", (level, now, was, at)).rowcount:\n            break\n        db.others = 0\n' + END)

# ---- Exercise 3
wrong(3, "first come, first served", ("sum(min(n, mine) for n in line.values())", "sum(line.values())"))
wrong(3, "only its own tokens", ("sum(min(n, mine) for n in line.values())", "mine"))
wrong(3, "its own, times the customers", ("sum(min(n, mine) for n in line.values())", "mine * len(line)"))
wrong(3, "forgets what it had waiting", ("waiting.get(customer, 0) + tokens", "tokens"))
wrong(3, "forgets this job", ("waiting.get(customer, 0) + tokens", "waiting.get(customer, 0)"))
wrong(3, "changes the dict", ("line = {**waiting, customer: mine}", "line = waiting\n    line[customer] = mine"))
wrong(3, "exactly the promise is a no", ("wait > promise", "wait >= promise"))
wrong(3, "a no with the whole wait", ('"no", wait - promise', '"no", wait'))
wrong(3, "compares tokens", ("line.values()) / rate", "line.values())"))
wrong(3, "max for min", ("min(n, mine)", "max(n, mine)"))
wrong(3, "only the others", ("for n in line.values()", "for c, n in line.items() if c != customer"))
wrong(3, "waits for this job's turn, and not for its last", ("min(n, mine)", "min(n, tokens)"))
right(3, "a loop", ("    wait = sum(min(n, mine) for n in line.values()) / rate\n", "    wait = 0\n    for who, n in waiting.items():\n        if who != customer:\n            wait += min(n, mine) / rate\n    wait += mine / rate\n"))
right(3, "a copy", ("{**waiting, customer: mine}", "dict(waiting) | {customer: mine}"))
right(3, "with if", ("min(n, mine)", "(n if n < mine else mine)"))

# ---- Exercise 4: each fault of the pull request, put back into the answer
WITH = '''        with alone(db):
            wait = room(db, clock.now())
            got = None if wait else claim(db)
            if got:
                job, customer, doc, most = got
                take(db, most, clock.now())
                charge(db, customer, most)
        if not got:
            clock.sleep(wait or 1)
            return
'''
LINE = "    wait = sum(min(n, mine) for n in line.values()) / RATE\n"
wrong(4, "a bucket for each worker", ("        self.clock = clock\n", "        self.clock = clock\n        self.bucket = Bucket(1_000_000, size=80_000)\n"), ("room(db, clock.now())", "self.bucket.take(0, clock.now())"), ("take(db, most, clock.now())", "self.bucket.take(most, clock.now())"))
wrong(4, "claims first, and then waits", (WITH, '''        with alone(db):
            got = claim(db)
        if not got:
            clock.sleep(1)
            return
        job, customer, doc, most = got
        charge(db, customer, most)
        clock.sleep(take(db, most, clock.now()))
'''))
wrong(4, "claims, and hands back after the sleep", (WITH, '''        with alone(db):
            wait = room(db, clock.now())
            got = claim(db)
            if got and not wait:
                job, customer, doc, most = got
                take(db, most, clock.now())
                charge(db, customer, most)
        if not got or wait:
            clock.sleep(wait or 1)
            if got:
                hand_back(db, got[0])
            return
'''))
wrong(4, "a turn is a job", ("charge(db, customer, most)", "charge(db, customer, 1)"), ("charge(db, customer, answer.used - most)", "pass"), ("charge(db, customer, -most)", "charge(db, customer, -1)"))
wrong(4, "the answer isn't counted", ("tokens + MOST", "tokens"))
wrong(4, "nothing is given back to the bucket", ("        give_back(db, most - answer.used)\n", ""))
wrong(4, "nothing is given back to the customer", ("        charge(db, customer, answer.used - most)\n", ""))
wrong(4, "given back the wrong way round", ("answer.used - most)", "most - answer.used)"))
wrong(4, "full is full for everyone", (LINE, "    wait = sum(line.values()) / RATE\n"))
wrong(4, "a no without a time", ('return "no", wait - PROMISE', "return None"))
wrong(4, "a no that's put in the line anyway", ('return "no", wait - PROMISE', 'add(db, customer, doc, tokens + MOST)\n        return "no", wait - PROMISE'))
wrong(4, "the worker waits out a refusal by itself", ("            hold_off(db, error.wait, clock.now())\n", "            clock.sleep(error.wait)\n"))
wrong(4, "no hold_off", ("            hold_off(db, error.wait, clock.now())\n", ""))
wrong(4, "the customer pays for a refusal", ("            charge(db, customer, -most)\n", ""))
wrong(4, "a refused job is lost", ("            hand_back(db, job)\n", ""))
wrong(4, "room outside the lock", ("        with alone(db):\n            wait = room(db, clock.now())\n", "        wait = room(db, clock.now())\n        with alone(db):\n"))
wrong(4, "no lock at all", ("        with alone(db):\n", "        if True:\n"))
wrong(4, "sleeps inside the lock", ("        if not got:\n            clock.sleep(wait or 1)\n            return\n", "            if not got:\n                clock.sleep(wait or 1)\n        if not got:\n            return\n"))
wrong(4, "nothing to do, and no sleep", ("clock.sleep(wait or 1)", "clock.sleep(wait)"))
wrong(4, "forgets to save", ("        save(db, job, answer.text)\n", ""))
wrong(4, "charges the bucket twice", ("take(db, most, clock.now())", "take(db, 2 * most, clock.now())"))
right(4, "the calls to the database in another order", ("                take(db, most, clock.now())\n                charge(db, customer, most)\n", "                charge(db, customer, most)\n                take(db, most, clock.now())\n"))
right(4, "always sleeps a second", ("clock.sleep(wait or 1)", "clock.sleep(max(wait, 1))"))
right(4, "saves first", ("        give_back(db, most - answer.used)\n        charge(db, customer, answer.used - most)\n        save(db, job, answer.text)\n", "        save(db, job, answer.text)\n        left = most - answer.used\n        give_back(db, left)\n        charge(db, customer, -left)\n"))
right(4, "gives the bucket its tokens back before it holds off", ("            hold_off(", "            give_back(db, most)\n            hold_off("))

# ---- Exercise 5
CHARGE = "self.used[who] += tokens / self.weights.get(who, 1)"
wrong(5, "one queue for everyone", whole="class FairQueue:\n    def __init__(self, weights):\n        self.jobs = []\n\n    def add(self, customer, job, tokens):\n        self.jobs.append((customer, job))\n\n    def next(self):\n        return self.jobs.pop(0) if self.jobs else None\n")
wrong(5, "a turn is a job", (CHARGE, "self.used[who] += 1 / self.weights.get(who, 1)"))
wrong(5, "no weights", (CHARGE, "self.used[who] += tokens"))
wrong(5, "times the weight", (CHARGE, "self.used[who] += tokens * self.weights.get(who, 1)"))
wrong(5, "no mark", ("max(had, self.floor)", "had"))
wrong(5, "everyone starts at the mark", ("max(had, self.floor)", "self.floor"))
wrong(5, "starts from the highest", ("max(had, self.floor)", "max([had, *self.used.values()])"))
wrong(5, "the mark only counts for new names", ("self.used[customer] = max(had, self.floor)", "self.used.setdefault(customer, self.floor)"))
wrong(5, "looks at who's waiting now, and forgets an empty queue", ("max(had, self.floor)", "max(had, min((self.used[c] for c, line in self.lines.items() if line), default=0))"))
wrong(5, "the last job first", ("pop(0)", "pop()"))
wrong(5, "picks a customer with nothing waiting", ("in self.lines if self.lines[who]]", "in self.lines]"))
wrong(5, "shared between queues", ("class FairQueue:\n    def __init__(self, weights):\n        self.weights = weights\n        self.lines = {}  # customer -> [(job, tokens), ...]\n        self.used = {}\n", "class FairQueue:\n    lines = {}\n    used = {}\n\n    def __init__(self, weights):\n        self.weights = weights\n"))
wrong(5, "takes turns by the last one served", ("min(ready, key=lambda who: (self.used[who], who))", "sorted(ready)[0]"))
right(5, "reads the mark from the lowest of those waiting", ("who = min(ready, key=lambda who: (self.used[who], who))", "who = sorted(ready, key=lambda name: (self.used[name], name))[0]"))
right(5, "the mark is set after the charge, from a copy", ("        self.floor = self.used[who]\n        " + CHARGE, "        before = self.used[who]\n        " + CHARGE + "\n        self.floor = before"))
right(5, "a deque and a list of names", ("line.append((job, tokens))", "line += [(job, tokens)]"))
