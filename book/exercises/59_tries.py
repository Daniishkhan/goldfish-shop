"""Answers to chapter 59's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 59 tries them all."""

# ---- Exercise 1
for n in (0, 10, 15, 20, 22, 25, 31, 40, 60):
    wrong(1, f"a spread of {n}", ("SPREAD = 29", f"SPREAD = {n}"))
right(1, "a spread of 30", ("SPREAD = 29", "SPREAD = 30"))
right(1, "a spread of 28", ("SPREAD = 29", "SPREAD = 28"))

# ---- Exercise 2
SKIP = '''        if escaped:
            escaped = False
        elif inside and char == "\\\\":
            escaped = True
        elif char == '"':
            inside = not inside
'''
NUMBER = '''    if not inside:
        text = re.sub(r"-?\\d[\\d.eE+-]*$", "", text)
'''
wrong(2, "only the number is fixed", (SKIP, '        if char == \'"\':\n            inside = not inside\n'))
wrong(2, "only the quote is fixed", (NUMBER, ""))
wrong(2, "looks one character back", ("    for char in text:\n" + SKIP, '    for i, char in enumerate(text):\n        if char == \'"\' and text[i - 1:i] != "\\\\":\n            inside = not inside\n'))
wrong(2, "cuts digits inside a text too", ("    if not inside:\n        text = re.sub", "    if True:\n        text = re.sub"))
wrong(2, "cuts only digits", (r'[\d.eE+-]*$', r'\d*$'))
wrong(2, "leaves a minus and says it's -4", (r'-?\d[\d.eE+-]*$', r'\d$'))
wrong(2, "drops everything after the last comma", (NUMBER, '    if not inside and "," in text:\n        text = text[:text.rindex(",")]\n'))
wrong(2, "drops true as well", (r'-?\d[\d.eE+-]*$', r'[\w.+-]+$'))
wrong(2, "drops a finished number", (NUMBER, '    text = re.sub(r"-?\\d[\\d.eE+-]*,?$", "", text)\n'))
wrong(2, "returns {} for nothing", ("    return None\n", "    return {}\n"))
wrong(2, "escaped is never put back", ("            escaped = False\n        elif inside", "            pass\n        elif inside"))
wrong(2, "json.loads or nothing", whole='import json\n\n\ndef so_far(text):\n    try:\n        return json.loads(text)\n    except ValueError:\n        return None\n')
right(2, "takes the number off with rstrip", (NUMBER, '    if not inside and text[-1:].isdigit() or not inside and text[-1:] in tuple(".eE+-") and text[-4:] != "true" and text[-5:] != "false":\n        text = text.rstrip("0123456789.eE+-")\n'))
right(2, "counts the backslashes", ("    for char in text:\n" + SKIP, '    for i, char in enumerate(text):\n        before = text[:i]\n        slashes = len(before) - len(before.rstrip("\\\\"))\n        if char == \'"\' and slashes % 2 == 0:\n            inside = not inside\n'))
right(2, "written by hand", whole=r'''import json


class Cut(Exception):
    pass


def so_far(text):
    def space(i):
        while i < len(text) and text[i] in " \n\t\r":
            i += 1
        return i

    def string(i):
        out, j = "", i + 1
        while j < len(text):
            if text[j] == '"':
                return json.loads(text[i:j + 1]), j + 1, True
            size = 1
            if text[j] == "\\":
                size = 6 if text[j + 1:j + 2] == "u" else 2
                if j + size > len(text):
                    break
            out += text[j:j + size]
            j += size
        return json.loads('"' + out + '"'), len(text), False

    def value(i):
        i = space(i)
        if i >= len(text):
            raise Cut
        if text[i] == '"':
            return string(i)
        if text[i] == "[":
            out, i = [], space(i + 1)
            while i < len(text) and text[i] != "]":
                try:
                    item, i, whole = value(i)
                except Cut:
                    return out, len(text), False
                out.append(item)
                if not whole:
                    return out, len(text), False
                i = space(i)
                if text[i:i + 1] == ",":
                    i = space(i + 1)
            return out, i + 1, i < len(text)
        if text[i] == "{":
            out, i = {}, space(i + 1)
            while i < len(text) and text[i] != "}":
                name, i, whole = string(i)
                i = space(i)
                if not whole or i >= len(text):
                    return out, len(text), False
                try:
                    out[name], i, whole = value(i + 1)
                except Cut:
                    return out, len(text), False
                if not whole:
                    return out, len(text), False
                i = space(i)
                if text[i:i + 1] == ",":
                    i = space(i + 1)
            return out, i + 1, i < len(text)
        for word, means in (("true", True), ("false", False), ("null", None)):
            if text.startswith(word, i):
                return means, i + len(word), True
        j = i
        while j < len(text) and text[j] in "0123456789.eE+-":
            j += 1
        if j == len(text) or j == i:
            raise Cut
        return json.loads(text[i:j]), j, True

    try:
        return value(0)[0]
    except Cut:
        return None
''')

# ---- Exercise 3: each fault of the pull request, put back by itself, and more
wrong(3, "looks, and then takes: no BEGIN", ('    db.execute("BEGIN IMMEDIATE")\n', ""), ('    db.execute("COMMIT")\n', ""))
wrong(3, "a plain BEGIN", ("BEGIN IMMEDIATE", "BEGIN"))
wrong(3, "refused requests are written down", ("    if used < LIMIT:\n        db.execute", "    if True:\n        db.execute"))
wrong(3, "always says 60", ("oldest + WINDOW - now", "WINDOW"))
wrong(3, "no chance in the wait", ("wait + 10 * clock.dice()", "wait"))
wrong(3, "chance in place of the wait", ("wait + 10 * clock.dice()", "10 * clock.dice()"))
wrong(3, "each try is a new request", ("            pass  # it's still the same request\n    return", "            return handle(db, key, request, model, clock)\n    return"))
wrong(3, "one try", ("range(3)", "range(1)"))
wrong(3, "four tries", ("range(3)", "range(4)"))
wrong(3, "never gives up", ("    for _ in range(3):", "    while True:"))
wrong(3, "old rows stay", ('    db.execute("DELETE FROM asks WHERE key = ? AND at <= ?",\n               (key, now - WINDOW))\n', ""), ('WHERE key = ?",\n        (key,)', 'WHERE key = ? AND at > ?",\n        (key, now - WINDOW)'))
wrong(3, "60 seconds old still counts", ("at <= ?", "at < ?"))
wrong(3, "eleven", ("if used < LIMIT:", "if used <= LIMIT:"), ("if used < LIMIT else", "if used <= LIMIT else"))
wrong(3, "deletes other keys' rows only", ("DELETE FROM asks WHERE key = ?", "DELETE FROM asks WHERE key != ?"))
wrong(3, "one limit for all keys", ('FROM asks WHERE key = ?",\n        (key,)', 'FROM asks",\n        ()'))
wrong(3, "locks while the model works", ('    db.execute("COMMIT")\n', ""), ('    for _ in range(3):\n        try:\n            return {"status": 200, "text": model.ask(request)}\n', '    for _ in range(3):\n        try:\n            text = model.ask(request)\n            db.execute("COMMIT")\n            return {"status": 200, "text": text}\n'))
wrong(3, "no COMMIT after a refusal", ('    db.execute("COMMIT")\n    return', '    if used < LIMIT:\n        db.execute("COMMIT")\n    return'))
right(3, "one INSERT that looks for itself", whole='''LIMIT, WINDOW = 10, 60


def handle(db, key, request, model, clock):
    now = clock.now()
    db.execute("delete from asks where key = ? and at <= ?", (key, now - WINDOW))
    took = db.execute("""insert into asks select ?, ?
        where (select count(*) from asks where key = ?) < ?""", (key, now, key, LIMIT)).rowcount
    if not took:
        first = db.execute("select min(at) from asks where key = ?", (key,)).fetchone()[0]
        return {"status": 429, "wait": first + WINDOW - now + 10 * clock.dice()}
    tries = 0
    while tries < 3:
        tries += 1
        try:
            return {"status": 200, "text": model.ask(request)}
        except Exception:
            continue
    return {"status": 503}
''')
right(3, "takes a place, and gives it back if it was one too many", ("    if used < LIMIT:\n        db.execute(\"INSERT INTO asks VALUES (?, ?)\", (key, now))\n", "    if not used >= LIMIT:\n        db.execute(\"insert into asks (at, key) values (?, ?)\", (now, key))\n"), ("BEGIN IMMEDIATE", "begin exclusive"))

# ---- Exercise 4
PLAIN = '''class Limiter:
    def __init__(self, limit, seconds):
        self.limit, self.seconds, self.times = limit, seconds, {}

    def ask(self, who, now):
        for name in list(self.times):
            self.times[name] = [t for t in self.times[name] if now - t < self.seconds]
            if not self.times[name]:
                del self.times[name]
        mine = self.times.get(who, [])
        if len(mine) < self.limit:
            self.times[who] = mine + [now]
            return 0
        return mine[0] + self.seconds - now

    def held(self):
        return sum(map(len, self.times.values()))
'''
right(4, "a list for each customer, swept each time", whole=PLAIN)
right(4, "one list for everyone", whole='''class Limiter:
    def __init__(self, limit, seconds):
        self.limit, self.seconds, self.all = limit, seconds, []

    def ask(self, who, now):
        self.all = [x for x in self.all if now - x[1] < self.seconds]
        mine = [at for name, at in self.all if name == who]
        if len(mine) >= self.limit:
            return min(mine) - now + self.seconds
        self.all += [(who, now)]
        return 0

    def held(self):
        return len(self.all)
''')
wrong(4, "sweeps only the one who asks", ("        for name in list(self.times):", "        for name in [who] if who in self.times else []:"), whole=PLAIN)
wrong(4, "keeps the empty names", ("            if not self.times[name]:\n                del self.times[name]\n", ""), whole=PLAIN)
wrong(4, "still counts at exactly 60", ("now - t < self.seconds", "now - t <= self.seconds"), whole=PLAIN)
wrong(4, "counts refused ones", ("        return mine[0] +", "        self.times[who] = mine + [now]\n        return mine[0] +"), whole=PLAIN)
wrong(4, "waits for the newest", ("mine[0]", "mine[-1]"), whole=PLAIN)
wrong(4, "always waits the whole window", ("mine[0] + self.seconds - now", "self.seconds"), whole=PLAIN)
wrong(4, "one too many", ("len(mine) < self.limit", "len(mine) <= self.limit"), whole=PLAIN)
wrong(4, "returns True", ("            return 0\n", "            return True\n"), whole=PLAIN)
wrong(4, "says when, not how long", ("mine[0] + self.seconds - now", "mine[0] + self.seconds"), whole=PLAIN)
wrong(4, "whole seconds only", ("mine[0] + self.seconds - now", "int(mine[0] + self.seconds - now)"), ("self.times[who] = mine + [now]", "self.times[who] = mine + [int(now)]"), whole=PLAIN)
wrong(4, "held counts customers", ("sum(map(len, self.times.values()))", "len(self.times)"), whole=PLAIN)
wrong(4, "a set for each customer's times", ("mine + [now]", "sorted(set(mine + [now]))"), whole=PLAIN)
wrong(4, "sweeps everything when it's big", ("        for name in list(self.times):", "        for name in list(self.times) if len(self.times) > 1000 else [who] if who in self.times else []:"), whole=PLAIN)
wrong(4, "every full minute", whole='''class Limiter:
    def __init__(self, limit, seconds):
        self.limit, self.seconds, self.count, self.at = limit, seconds, {}, None

    def ask(self, who, now):
        if now // self.seconds != self.at:
            self.count, self.at = {}, now // self.seconds
        if self.count.get(who, 0) < self.limit:
            self.count[who] = self.count.get(who, 0) + 1
            return 0
        return (self.at + 1) * self.seconds - now

    def held(self):
        return sum(self.count.values())
''')
wrong(4, "a token bucket", whole='''class Limiter:
    def __init__(self, limit, seconds):
        self.limit, self.seconds, self.b = limit, seconds, {}

    def ask(self, who, now):
        level, at = self.b.get(who, (self.limit, now))
        level = min(self.limit, level + (now - at) * self.limit / self.seconds)
        if level >= 1:
            self.b[who] = (level - 1, now)
            return 0
        self.b[who] = (level, now)
        return (1 - level) * self.seconds / self.limit

    def held(self):
        return len(self.b)
''')

# ---- Exercise 5
START = unsolved(5).rsplit("    return True\n", 1)[0]
END = "    return True\n"
EDGE = "    a = Limiter(3, 60)\n    if [a.allow('A', n) for n in (57, 58, 59, 61)] != [True] * 3 + [False]:\n        return False\n"
KEEPS = "    a = Limiter(1, 60)\n    if [a.allow('A', n) for n in (0, 50, 70)] != [True, False, True]:\n        return False\n"
EXACT = "    a = Limiter(1, 60)\n    if [a.allow('A', n) for n in (0, 60)] != [True, True]:\n        return False\n"
OTHER = "    a = Limiter(1, 10)\n    if [a.allow('A', n) for n in (0, 15)] != [True, True]:\n        return False\n"
SPREAD = "    a = Limiter(2, 60)\n    if [a.allow('A', n) for n in (0, 50, 61, 70)] != [True, True, True, False]:\n        return False\n"
right(5, "five more tests, by hand", whole=START + EDGE + KEEPS + EXACT + OTHER + SPREAD + END)
for name, one in {"the edge": EDGE, "a customer who keeps asking": KEEPS, "the exact second": EXACT, "another window": OTHER, "spread out": SPREAD}.items():
    rest = "".join(t for t in (EDGE, KEEPS, EXACT, OTHER, SPREAD) if t != one)
    (right if name == "the edge" else wrong)(5, f"everything but {name}", whole=START + rest + END)
wrong(5, "always False", whole="def fine(Limiter):\n    return False\n")
wrong(5, "always True", whole="def fine(Limiter):\n    return True\n")
wrong(5, "thinks that exactly 60 still counts", whole=START + EDGE + KEEPS + EXACT.replace("[True, True]", "[True, False]") + OTHER + SPREAD + END)
wrong(5, "random, but always 60 seconds", ("dice.randint(5, 90)", "60"))
wrong(5, "random, and it takes the limiter's word", ("            if used < limit:\n                let_in", "            if a.allow(who, now):\n                let_in"))
wrong(5, "random, and only 2 requests long", ("range(30)", "range(2)"))
right(5, "random, with a list for each customer", ("let_in, now = Limiter(limit, seconds), [], 0", "let_in, now = Limiter(limit, seconds), {'A': [], 'B': []}, 0"), ("sum(name == who and now - at < seconds\n                       for at, name in let_in)", "len([t for t in let_in[who] if t > now - seconds])"), ("let_in.append((now, who))", "let_in[who].append(now)"))

# ---- Exercise 6
wrong(6, "spends the oldest first", ("sorted(self.lots[who], key=lambda x: x[0])", "self.lots[who]"))
wrong(6, "spends the last to run out first", ("key=lambda x: x[0])", "key=lambda x: -x[0])"))
wrong(6, "still there at 100", ("if now < until)", "if now <= until)"), ("if now < lot[0]", "if now <= lot[0]"))
wrong(6, "takes what there is", ("            return False\n        taken", "            amount = self.balance(who, now)\n        taken"))
wrong(6, "job names are shared", ("(who, job) in self.paid", "job in self.paid"), ("self.paid[who, job]", "self.paid[job]"), ("(who, job) not in self.paid", "job not in self.paid"), ("self.paid.pop((who, job))", "self.paid.pop(job)"))
wrong(6, "a refused job is remembered", ("        if amount > self.balance(who, now):\n", "        if amount > self.balance(who, now):\n            self.paid[who, job] = []\n"))
wrong(6, "checks the balance before the job", ("        if job is not None and (who, job) in self.paid:\n            return True\n        if amount > self.balance(who, now):\n            return False\n", "        if amount > self.balance(who, now):\n            return False\n        if job is not None and (who, job) in self.paid:\n            return True\n"))
wrong(6, "no job is a job too", ("if job is not None and (who", "if (who"), ("        if job is not None:\n            self.paid", "        if True:\n            self.paid"))
wrong(6, "a refund is a new lot that lasts", ("            lot[1] += some\n", "            self.add(who, some)\n"))
wrong(6, "a refund can be had twice", ("self.paid.pop((who, job))", "self.paid[who, job]"))
wrong(6, "only the first lot comes back", ("            lot[1] += some\n        return True", "            lot[1] += some\n            break\n        return True"))
wrong(6, "a sent-twice job says False", ("in self.paid:\n            return True", "in self.paid:\n            return False"))
right(6, "with a heap of single credits", whole='''class Credits:
    def __init__(self):
        self.ends, self.jobs = {}, {}

    def add(self, who, amount, until=None):
        self.ends.setdefault(who, []).extend([until if until is not None else 10**12] * amount)

    def balance(self, who, now):
        return len([e for e in self.ends.get(who, []) if e > now])

    def spend(self, who, amount, now, job=None):
        if job and job in self.jobs.get(who, {}):
            return True
        live = sorted(e for e in self.ends.get(who, []) if e > now)
        if len(live) < amount:
            return False
        self.ends[who] = live[amount:]
        if job:
            self.jobs.setdefault(who, {})[job] = live[:amount]
        return True

    def refund(self, who, job):
        back = self.jobs.get(who, {}).pop(job, None)
        if back is None:
            return False
        self.ends[who] += back
        return True
''')
