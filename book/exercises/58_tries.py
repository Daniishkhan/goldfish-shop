"""Answers to chapter 58's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 58 tries them all."""

# ---- Exercise 1
for n in (0, 5, 8, 36, 60, 1080):
    wrong(1, f"hold for {n}", ("HOLD_MINUTES = 10", f"HOLD_MINUTES = {n}"))
for n in (9, 15, 35):
    right(1, f"hold for {n}", ("HOLD_MINUTES = 10", f"HOLD_MINUTES = {n}"))

# ---- Exercise 2
FIND = "SELECT 1 FROM inbox WHERE question = :question"
wrong(2, "any mail at all", (FIND, "SELECT 1 FROM inbox"))
wrong(2, "always ready", ("ELSE 'waiting'", "ELSE 'ready'"))
wrong(2, "never ready", ("THEN 'ready'", "THEN 'waiting'"))
wrong(2, "every job", ("        WHERE id = :job\n", ""))
wrong(2, "forgets what it waits for", ("waits_for = :question,", "waits_for = NULL,"))
wrong(2, "mail for the job, whatever the question", (FIND, "SELECT 1 FROM inbox WHERE question LIKE :job || '%'"))
wrong(2, "an empty answer doesn't count", (FIND, FIND + " AND answer IS NOT NULL"))
wrong(2, "compares with the last question", (FIND, "SELECT 1 FROM inbox WHERE question = waits_for"))
wrong(2, "unsolved", whole=unsolved(2))
right(2, "with IN", ("EXISTS (\n                SELECT 1 FROM inbox WHERE question = :question)", ":question IN (SELECT question FROM inbox)"))
right(2, "with IIF, in lower case", whole=answer(2).split("def wait_for")[0] + '''def wait_for(job, question):
    db.execute("""update jobs set waits_for = ?1, state = iif(
        (select count(*) from inbox where question = ?1) > 0, 'ready', 'waiting')
        where id = ?2""", (question, job))
''')
right(2, "in a transaction", whole=answer(2).split("def wait_for")[0] + '''def wait_for(job, question):
    db.execute("BEGIN IMMEDIATE")
    there = db.execute("SELECT 1 FROM inbox WHERE question = ?", (question,)).fetchone()
    db.execute("UPDATE jobs SET state = ?, waits_for = ? WHERE id = ?", ("ready" if there else "waiting", question, job))
    db.execute("COMMIT")
''')

# ---- Exercise 3
wrong(3, "always True", whole="def can_freeze(kinds):\n    return True\n")
wrong(3, "holds two things", whole='''def can_freeze(kinds):
    for steps in kinds.values():
        held = 0
        for what, thing in steps:
            held += 1 if what == "take" else -1
            if held > 1:
                return True
    return False
''')
wrong(3, "only the same thing twice", whole='''def can_freeze(kinds):
    for steps in kinds.values():
        held = []
        for what, thing in steps:
            if what == "give":
                held.remove(thing)
            elif thing in held:
                return True
            else:
                held.append(thing)
    return False
''')
PAIRS = '''def can_freeze(kinds):
    arrows = set()
    for steps in kinds.values():
        held = []
        for what, thing in steps:
            if what == "give":
                held.remove(thing)
            else:
                arrows |= {(one, thing) for one in held}
                held.append(thing)
    return any((b, a) in arrows for a, b in arrows)
'''
wrong(3, "only pairs, no longer rings", whole=PAIRS)
right(3, "only the newest thing it holds (the older ones reach it anyway)", ("for one in held:", "for one in held[-1:]:"))
wrong(3, "only the first thing it holds", ("for one in held:", "for one in held[:1]:"))
wrong(3, "never gives back", ("                held.remove(thing)\n", ""))
wrong(3, "gives everything back", ("held.remove(thing)", "held.clear()"))
wrong(3, "one job at a time", ("    for steps in kinds.values():\n        held = []", "    for steps in list(kinds.values())[:1]:\n        held = []"))
wrong(3, "keeps the last job's things", ("    arrows = {}\n    for steps in kinds.values():\n        held = []", "    arrows, held = {}, []\n    for steps in kinds.values():\n        held.append('x')"))
wrong(3, "starts from one place only", ("for start in arrows)", "for start in list(arrows)[:1])"))
wrong(3, "arrows in a set of held", ("        held = []", "        held = set()"), ("held.append(thing)", "held.add(thing)"))
right(3, "with graphlib", whole='''from graphlib import CycleError, TopologicalSorter


def can_freeze(kinds):
    arrows = {}
    for steps in kinds.values():
        held = []
        for what, thing in steps:
            if what == "give":
                held.remove(thing)
            else:
                for one in held:
                    if one == thing:
                        return True
                    arrows.setdefault(one, []).append(thing)
                held.append(thing)
    try:
        list(TopologicalSorter(arrows).static_order())
        return False
    except CycleError:
        return True
''')
right(3, "square the arrows until nothing is new", whole=PAIRS.replace("    return any((b, a) in arrows for a, b in arrows)\n", '''    while True:
        more = arrows | {(a, d) for a, b in arrows for c, d in arrows if b == c}
        if more == arrows:
            return any(a == b for a, b in arrows)
        arrows = more
'''))
right(3, "a Counter for what it holds", ("held = []", "held = __import__('collections').Counter()"), ("held.remove(thing)", "held.subtract([thing])"), ("for one in held:", "for one in +held:"), ("held.append(thing)", "held[thing] += 1"))

# ---- Exercise 4
wrong(4, "the pull request as it was", whole=unsolved(4))
wrong(4, "fault back: tests once", ("    # main has moved while they were reading\n    if not (yield from in_a_sandbox(world, change, test)):\n        return \"failed\"\n", ""))
wrong(4, "fault back: new files left out", ("box.commit()", "box.diff()"))
wrong(4, "fault back: a dead sandbox ends it", ("        except Gone:\n            pass  # take another, from the last change\n", ""))
wrong(4, "fault back: the dead one isn't closed", ("            return use(box)\n        except Gone:\n            pass  # take another, from the last change\n        finally:\n            box.close()\n", "            result = use(box)\n            box.close()\n            return result\n        except Gone:\n            pass\n"))
wrong(4, "never closed at all", ("            box.close()\n", "            pass\n"))
wrong(4, "starts from nothing each time", ("            world, change, work)", "            world, {}, work)"))
wrong(4, "tests only after the review", ("    if not (yield from in_a_sandbox(world, change, test)):\n        return \"failed\"\n    if (yield", "    if (yield"))
wrong(4, "gives up when one dies", ("            pass  # take another, from the last change", "            return 'done', None, change"))
wrong(4, "says yes for the reviewer", ('    if (yield "review", change) != "yes":\n        return "refused"\n', '    yield "review", change\n'))
wrong(4, "merges before the review", ('    if (yield "review", change) != "yes":', '    world.merge(change)\n    if (yield "review", change) != "yes":'))
wrong(4, "the main from the start", ("    notes, change = [], {}\n", "    notes, change = [], {}\n    first = world.main()\n    world.main = lambda: dict(first)\n"))
wrong(4, "forgets the answers", ("        notes.append((yield \"answer\", text))", "        yield \"answer\", text"))
wrong(4, "holds it while it asks", whole='''class Gone(Exception):
    pass


def fix_ticket(ticket, world):
    notes, change = [], {}
    box = yield "sandbox", None
    box.checkout(world.main())
    while True:
        what, text = world.agent.work(box, ticket, notes)
        change = box.commit()
        if what == "done":
            break
        notes.append((yield "answer", text))
    box.close()
    for round in (1, 2):
        box = yield "sandbox", None
        box.checkout(world.main())
        box.apply(change)
        good = box.tests_pass()
        box.close()
        if not good:
            return "failed"
        if round == 1 and (yield "review", change) != "yes":
            return "refused"
    world.merge(change)
    return "merged"
''')
right(4, "everything in one loop", whole='''class Gone(Exception):
    pass


def fix_ticket(ticket, world):
    notes, change, stage = [], {}, "work"
    while True:
        box = yield "sandbox", None
        try:
            box.checkout(world.main())
            box.apply(change)
            if stage == "work":
                what, text = world.agent.work(box, ticket, notes)
                change = box.commit()
            elif not box.tests_pass():
                return "failed"
            elif stage == "last":
                world.merge(change)
                return "merged"
        except Gone:
            continue
        finally:
            box.close()
        if stage == "test":
            if (yield "review", change) != "yes":
                return "refused"
            stage = "last"
        elif what == "done":
            stage = "test"
        else:
            notes.append((yield "answer", text))
''')
right(4, "merges inside the last sandbox", ("    if not (yield from in_a_sandbox(world, change, test)):\n        return \"failed\"\n    world.merge(change)\n", "    good = yield from in_a_sandbox(world, change, lambda box: box.tests_pass() and (world.merge(change) or True))\n    if not good:\n        return \"failed\"\n"))
right(4, "it's closed after the except", ("        finally:\n            box.close()\n", "        except BaseException:\n            box.close()\n            raise\n        box.close()\n"), ("            return use(box)\n", "            result = use(box)\n            box.close()\n            return result\n"))

# ---- Exercise 5
wrong(5, "wait doesn't look in the inbox", ("            WHERE id = ?\"\"\", (key, until, job))\n        self.wake(key)", "            WHERE id = ?\"\"\", (key, until, job))"))
wrong(5, "deliver wakes nobody", ("VALUES (?, ?)\"\"\", (key, body))\n        self.wake(key)", "VALUES (?, ?)\"\"\", (key, body))"))
wrong(5, "the last message wins", ("INSERT OR IGNORE INTO inbox", "INSERT OR REPLACE INTO inbox"))
wrong(5, "oldest by name", ("ORDER BY turn LIMIT 1", "ORDER BY id LIMIT 1"))
wrong(5, "oldest by when it was added", ("ORDER BY turn LIMIT 1", "ORDER BY rowid LIMIT 1"))
wrong(5, "newest first", ("ORDER BY turn LIMIT 1", "ORDER BY turn DESC LIMIT 1"))
wrong(5, "claim leaves it ready", ("UPDATE jobs SET state = 'running'", "UPDATE jobs SET state = 'ready'"))
wrong(5, "tick is late by one", ("until <= ?", "until < ?"))
wrong(5, "tick wakes running jobs", ("WHERE state = 'waiting' AND until <= ?", "WHERE until <= ?"))
wrong(5, "tick says nothing", ("news = 'no answer'", "news = NULL"))
wrong(5, "a late answer wakes a running job", ("WHERE state = 'waiting' AND waits_for = ?\n", "WHERE waits_for = ?\n"))
wrong(5, "everybody is woken", ("WHERE state = 'waiting' AND waits_for = ?\n              AND waits_for IN (SELECT key FROM inbox)\n        \"\"\", (key,))", "WHERE state = 'waiting'\n        \"\"\")"))
wrong(5, "in memory", ("sqlite3.connect(path,", "sqlite3.connect(':memory:',"))
wrong(5, "starts afresh each time", ('            CREATE TABLE IF NOT EXISTS jobs (', '            DROP TABLE IF EXISTS jobs;\n            CREATE TABLE IF NOT EXISTS jobs ('))
wrong(5, "a message is used up", ("        self.db.execute(\"COMMIT\")\n\n    def wake", "        self.db.execute(\"DELETE FROM inbox\")\n        self.db.execute(\"COMMIT\")\n\n    def wake"))
wrong(5, "news from last time", ("waits_for = ?, until = ?, news = NULL", "waits_for = ?, until = ?"), ("                news = (SELECT body FROM inbox\n                        WHERE key = waits_for)", "                news = COALESCE(news, (SELECT body FROM inbox\n                        WHERE key = waits_for))"))
right(5, "three tables", whole='''import sqlite3


class Engine:
    def __init__(self, path):
        self.db = sqlite3.connect(path, isolation_level=None)
        self.db.executescript("""
            create table if not exists line (n integer primary key autoincrement, job, news);
            create table if not exists waits (job primary key, key, until);
            create table if not exists inbox (key primary key, body);
        """)

    def add(self, job):
        self.db.execute("insert into line (job) values (?)", (job,))

    def claim(self):
        return self.db.execute("delete from line where n = (select min(n) from line) returning job, news").fetchone()

    def wait(self, job, key, until):
        with self.db:
            self.db.execute("begin immediate")
            mail = self.db.execute("select body from inbox where key = ?", (key,)).fetchone()
            if mail:
                self.db.execute("insert into line (job, news) values (?, ?)", (job, mail[0]))
            else:
                self.db.execute("insert into waits values (?, ?, ?)", (job, key, until))

    def deliver(self, key, body):
        with self.db:
            self.db.execute("begin immediate")
            self.db.execute("insert or ignore into inbox values (?, ?)", (key, body))
            for (job,) in self.db.execute("delete from waits where key = ? returning job", (key,)).fetchall():
                self.db.execute("insert into line (job, news) values (?, ?)", (job, body))

    def tick(self, now):
        with self.db:
            self.db.execute("begin immediate")
            for (job,) in self.db.execute("delete from waits where until <= ? returning job", (now,)).fetchall():
                self.db.execute("insert into line (job, news) values (?, 'no answer')", (job,))
''')
right(5, "news is looked up when it's claimed", ("            RETURNING id, news\"\"\").fetchone()", "            RETURNING id, COALESCE(news, NULL)\"\"\").fetchone()"))
