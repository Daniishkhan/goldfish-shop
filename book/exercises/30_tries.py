"""Answers to chapter 30's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 30 tries them all."""

# ---- Exercise 1
for second in (0, 2, 3, 22, 24, 25, 29, 38, 39, 100, -1):
    wrong(1, f"it dies at {second}", ("DIES_AT = 23", f"DIES_AT = {second}"))
right(1, "a moment later", ("DIES_AT = 23", "DIES_AT = 23.5"))

# ---- Exercise 2
WORK = '''    saved = json.dumps(activity(f"{job}-{at}", *args))
'''
SAVE = '''    db.execute("INSERT INTO history VALUES (?, ?, ?)",
               (job, at, saved))
'''
wrong(2, "still one key for all", ('f"{job}-{at}"', '"a key"'))
wrong(2, "the key is the job", ('f"{job}-{at}"', "job"))
wrong(2, "the key is the place", ('f"{job}-{at}"', "at"))
wrong(2, "a new key each time", ("import json\n", "import json\nimport uuid\n"), ('f"{job}-{at}"', "str(uuid.uuid4())"))
wrong(2, "never saved", (SAVE, ""))
wrong(2, "returns nothing the first time", ("    return json.loads(saved)", ""))
wrong(2, "returns the text", ("    return json.loads(saved)", "    return saved"))
wrong(2, "returns the tuple as it is", (WORK, '    result = activity(f"{job}-{at}", *args)\n    saved = json.dumps(result)\n'), ("    return json.loads(saved)", "    return result"))
wrong(2, "saves an error as the answer", (WORK, '    try:\n        saved = json.dumps(activity(f"{job}-{at}", *args))\n    except Exception as error:\n        saved = json.dumps(str(error))\n'))
wrong(2, "records it first, with the right key", whole='''import json


def step(db, job, at, activity, *args):
    row = db.execute("SELECT result FROM history WHERE job = ? AND at = ?", (job, at)).fetchone()
    if row is not None:
        return json.loads(row[0])
    db.execute("INSERT INTO history VALUES (?, ?, ?)", (job, at, json.dumps("done")))
    result = activity(f"{job}-{at}", *args)
    db.execute("UPDATE history SET result = ? WHERE job = ? AND at = ?", (json.dumps(result), job, at))
    return json.loads(json.dumps(result))
''')
right(2, "another kind of key", ('f"{job}-{at}"', '("step", job, at)'))
right(2, "looks it up again after saving", ("    return json.loads(saved)", "    return step(db, job, at, activity, *args)"))
right(2, "a note first, that says it isn't done", whole='''import json


def step(db, job, at, activity, *args):
    for result, in db.execute("SELECT result FROM history WHERE job = ? AND at = ?", (job, at)):
        return json.loads(result)
    answer = activity(f"{at} of {job}", *args)
    with db:
        db.execute("INSERT INTO history (result, at, job) VALUES (?, ?, ?)", (json.dumps(answer), at, job))
    return json.loads(json.dumps(answer))
''')

# ---- Exercise 3
E3 = '''            answer = activities[name](f"{job}-{at}", *args)
            row = (json.dumps(answer),)
'''
I3 = '''            db.execute("INSERT INTO history VALUES (?,?,?,?)",
                       (job, at, name, row[0]))
'''
wrong(3, "never saves", (I3, ""))
wrong(3, "saves before the work", (E3 + I3, '            db.execute("INSERT INTO history VALUES (?, ?, ?, ?)", (job, at, name, "null"))\n' + E3))
wrong(3, "counts from 0", ("None, 0\n", "None, -1\n"))
wrong(3, "looks at the place and not the job", ("WHERE job = ? AND at = ?", "WHERE at = ?"), ("(job, at)).fetchone()", "(at,)).fetchone()"))
wrong(3, "looks up by name", ("AND at = ?", "AND name = ?"), ("(job, at)).fetchone()", "(job, name)).fetchone()"))
wrong(3, "an empty result counts as nothing", ("if row is None:", "if row is None or not json.loads(row[0]):"))
wrong(3, "no key", ('(f"{job}-{at}", *args)', "(*args)"))
wrong(3, "key without the place", ('f"{job}-{at}"', "job"))
wrong(3, "the first run sees the tuple", (E3, '            fresh = activities[name](f"{job}-{at}", *args)\n            row = (json.dumps(fresh),)\n'), (I3 + "        result = json.loads(row[0])", I3 + "            result = fresh\n        else:\n            result = json.loads(row[0])"))
wrong(3, "no return value", ("return end.value", "return None"))
wrong(3, "returns the last result", ("return end.value", "return result"))
wrong(3, "swallows an error", (E3, '            try:\n                row = (json.dumps(activities[name](f"{job}-{at}", *args)),)\n            except Exception as error:\n                row = (json.dumps(str(error)),)\n'))
wrong(3, "doesn't hand the results back", ("steps.send(result)", "next(steps)"))
wrong(3, "tries an error again on the spot, for ever", (E3, '            while row is None:\n                try:\n                    row = (json.dumps(activities[name](f"{job}-{at}", *args)),)\n                except ConnectionError:\n                    pass\n'))
right(3, "reads the whole history first", whole='''import json


def run(db, job, workflow, activities):
    old = dict(db.execute("SELECT at, result FROM history WHERE job = ?", (job,)))
    steps, at = workflow(job), 1
    try:
        asked = next(steps)
        while True:
            if at not in old:
                old[at] = json.dumps(activities[asked[0]](f"{job}-{at}", *asked[1:]))
                db.execute("INSERT INTO history (job, at, name, result) VALUES (?, ?, ?, ?)", (job, at, asked[0], old[at]))
            asked = steps.send(json.loads(old[at]))
            at += 1
    except StopIteration as end:
        return end.value
''')
right(3, "a generator around it", whole='''import json


def run(db, job, workflow, activities):
    def everything():
        return (yield from workflow(job))
    steps, result, at = everything(), None, 1
    while True:
        try:
            asked = steps.send(result)
        except StopIteration as end:
            return end.value
        found = db.execute("select result from history where job = ? and at = ?", (job, at)).fetchall()
        if not found:
            found = [[json.dumps(activities[asked[0]](f"{job}-{at}", *asked[1:]))]]
            db.execute("insert into history values (?, ?, ?, ?)", (job, at, asked[0], found[0][0]))
        result, at = json.loads(found[0][0]), at + 1
''')

# ---- Exercise 4: each fault of the pull request goes back into the right answer, one at a time
CHECK4 = '''    if not 1 <= amount <= limit:
        return "to a person"
'''
PAYBOOK = '''    yield "pay", job, amount
    yield "book", job, amount
'''
CHOOSE = "    return model.choose(complaint, limit)\n"
wrong(4, "chooses and pays in one step", (PAYBOOK, '    yield "book", job, amount\n'), (CHOOSE, "    amount = model.choose(complaint, limit)\n    if 1 <= amount <= limit:\n        bank.pay(key[:-2], amount, key)\n    return amount\n"))
wrong(4, "all three in one step", (CHECK4 + PAYBOOK, ""), (CHOOSE, "    amount = model.choose(complaint, limit)\n    bank.pay(key[:-2], amount, key)\n    books.add(key[:-2], amount, key)\n    return amount\n"))
wrong(4, "a new key for each payment", ("def text(key, job):", "import uuid\n\n\ndef text(key, job):"), ("bank.pay(job, amount, key)", "bank.pay(job, amount, str(uuid.uuid4()))"))
wrong(4, "one key for every job", ("bank.pay(job, amount, key)", 'bank.pay(job, amount, "pay")'))
wrong(4, "an outage becomes an answer", ("    bank.pay(job, amount, key)", '    try:\n        bank.pay(job, amount, key)\n    except Exception:\n        return "failed"'))
wrong(4, "an outage at the books is ignored", ("    books.add(job, amount, key)", "    try:\n        books.add(job, amount, key)\n    except Exception:\n        pass"))
wrong(4, "a text from the workflow", ('    yield "text", job\n', '    phone.text(job, "We\'re looking into it.")\n'))
wrong(4, "a text from the workflow, with a set", ("def settle(", "texted = set()\n\n\ndef settle("), ('    yield "text", job\n', '    if job not in texted:\n        texted.add(job)\n        phone.text(job, "We\'re looking into it.")\n'))
wrong(4, "a text without a key", (', "We\'re looking into it.", key)', ', "We\'re looking into it.")'))
wrong(4, "no text", ('    yield "text", job\n', ""))
wrong(4, "no limit", (CHECK4, ""))
wrong(4, "only an upper limit", ("not 1 <= amount <= limit", "amount > limit"))
wrong(4, "the limit itself is too much", ("not 1 <= amount <= limit", "not 1 <= amount < limit"))
wrong(4, "always 50", ("not 1 <= amount <= limit", "not 1 <= amount <= 50"))
wrong(4, "cuts it down to the limit", (CHECK4, "    amount = max(1, min(amount, limit))\n"))
wrong(4, "checks inside the step, so the model rolls again", (CHOOSE, "    amount = model.choose(complaint, limit)\n    if not 1 <= amount <= limit:\n        raise ConnectionError\n    return amount\n"))
wrong(4, "asks the model from the workflow", ('yield "choose", complaint, limit', "model.choose(complaint, limit)"))
wrong(4, "pays before it checks", (CHECK4 + '    yield "pay", job, amount\n', '    yield "pay", job, amount\n' + CHECK4))
wrong(4, "no payment", ('    yield "pay", job, amount\n', ""))
right(4, "pays and books in one step, with the choice recorded", (PAYBOOK, '    yield "pay", job, amount\n'), ("    bank.pay(job, amount, key)\n", "    bank.pay(job, amount, key)\n    books.add(job, amount, key)\n"))
right(4, "books first, with the job as its key", (PAYBOOK, '    yield "book", job, amount\n    yield "pay", job, amount\n'), ("bank.pay(job, amount, key)", "bank.pay(job, amount, job)"))
right(4, "the step reports a wrong amount, and the workflow decides", (CHOOSE, "    amount = model.choose(complaint, limit)\n    return amount if 1 <= amount <= limit else None\n"), ("not 1 <= amount <= limit", "amount is None"))

# ---- Exercise 5
wrong(5, "only the jobs that the bank knows", ("paid.keys() | books.keys() | letters.keys()", "paid.keys()"))
wrong(5, "only the jobs in the books", ("paid.keys() | books.keys() | letters.keys()", "books.keys()"))
wrong(5, "only jobs that all three know", ("paid.keys() | books.keys() | letters.keys()", "paid.keys() & books.keys() & letters.keys()"))
wrong(5, "the last payment counts", ("paid[job] = paid.get(job, 0) + amount", "paid[job] = amount"))
wrong(5, "a missing one is a 0", ("said = tuple(s.get(job) for s in (paid, books, letters))", "said = (paid.get(job, 0), books.get(job, 0), letters.get(job, 0))"))
wrong(5, "a 0 is a missing one", ("said = tuple(s.get(job) for s in (paid, books, letters))", "said = (paid.get(job) or None, books.get(job) or None, letters.get(job) or None)"))
wrong(5, "compares only the books and the bank", ("len(set(said)) > 1", "said[0] != said[1]"))
wrong(5, "owed is taken off by what was paid too much", ("max(0, letters.get(job, 0) - paid.get(job, 0))", "letters.get(job, 0) - paid.get(job, 0)"))
wrong(5, "owed by the books", ("letters.get(job, 0) - paid", "books.get(job, 0) - paid"))
wrong(5, "owed only if something was paid", ("        owed += max(0, letters.get(job, 0) - paid.get(job, 0))", "        if job in paid:\n            owed += max(0, letters.get(job, 0) - paid[job])"))
wrong(5, "paid twice only if it's wrong", ("if times[j] > 1)", "if times[j] > 1 and j in wrong)"))
wrong(5, "paid twice isn't sorted", ('sorted(j for j in times if times[j] > 1)', '[j for j, n in times.items() if n > 1]'))
right(5, "with a Counter", ("    paid, times = {}, {}\n", "    from collections import Counter\n    paid, times = Counter(), Counter()\n"))
right(5, "from a set", ("    everything = paid.keys() | books.keys() | letters.keys()", "    everything = {*paid, *books, *letters}"))
right(5, "adds it up with a loop inside a loop", ("    for job, amount in bank:\n        paid[job] = paid.get(job, 0) + amount\n        times[job] = times.get(job, 0) + 1\n", "    for job, _ in bank:\n        mine = [amount for other, amount in bank if other == job]\n        paid[job], times[job] = sum(mine), len(mine)\n"))
