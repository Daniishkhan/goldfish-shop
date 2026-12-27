"""Answers to chapter 38's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 38 tries them all."""

# ---- Exercise 1
for n in (1, 10, 15, 22, 24, 40, 120):
    wrong(1, f"{n} steps", ("STEPS_IN_ONE = 20 ", f"STEPS_IN_ONE = {n} "))
for n in (18, 21):
    right(1, f"{n} steps", ("STEPS_IN_ONE = 20 ", f"STEPS_IN_ONE = {n} "))

# ---- Exercise 2
LOOK = '''    if saved is not None:
        return saved[0]
'''
READ = '''    return db.execute(
        "SELECT note FROM notes WHERE claim = ? AND n = ?",
        (claim, n)).fetchone()[0]
'''
wrong(2, "doesn't look first", (LOOK, ""))
wrong(2, "an empty note doesn't count", ("saved is not None", "saved and saved[0]"))
wrong(2, "returns its own note", (READ, "    return note\n"))
wrong(2, "still replaces", ("""INSERT INTO notes VALUES (?, ?, ?)
           ON CONFLICT DO NOTHING""", """INSERT OR REPLACE INTO notes VALUES (?, ?, ?)"""))
wrong(2, "no conflict clause", ("\n           ON CONFLICT DO NOTHING", ""))
wrong(2, "looks at the step, and not at the claim", ('''"SELECT note FROM notes WHERE claim = ? AND n = ?",
        (claim, n)).fetchone()
    if''', '''"SELECT note FROM notes WHERE n = ?",
        (n,)).fetchone()
    if'''))
wrong(2, "looks at the claim, and not at the step", ('''"SELECT note FROM notes WHERE claim = ? AND n = ?",
        (claim, n)).fetchone()
    if''', '''"SELECT note FROM notes WHERE claim = ?",
        (claim,)).fetchone()
    if'''))
wrong(2, "returns the row", ("return saved[0]", "return saved"))
wrong(2, "remembers in the program", whole='''seen = {}
def step(db, claim, n, model):
    if (claim, n) not in seen:
        seen[claim, n] = model.ask(claim, n)
        db.execute("INSERT OR REPLACE INTO notes VALUES (?, ?, ?)", (claim, n, seen[claim, n]))
    return seen[claim, n]
''')
wrong(2, "looks again and keeps its own if empty", (READ, READ.rstrip() + " or note\n"))
right(2, "OR IGNORE", ("INSERT INTO notes", "INSERT OR IGNORE INTO notes"), ("\n           ON CONFLICT DO NOTHING", ""))
right(2, "catches the error", whole='''import sqlite3
def step(db, claim, n, model):
    def saved():
        return db.execute("select note from notes where claim = ? and n = ?", (claim, n)).fetchone()
    if saved() is None:
        note = model.ask(claim, n)
        try:
            db.execute("insert into notes values (?, ?, ?)", (claim, n, note))
        except sqlite3.IntegrityError:
            pass
    return saved()[0]
''')
right(2, "calls itself", whole='''def step(db, claim, n, model):
    for (note,) in db.execute("SELECT note FROM notes WHERE claim = ? AND n = ?", (claim, n)):
        return note
    db.execute("INSERT OR IGNORE INTO notes VALUES (?, ?, ?)", (claim, n, model.ask(claim, n)))
    return step(db, claim, n, model)
''')

# ---- Exercise 3
HEAD = answer(3)[:answer(3).index("def next_step")]
wrong(3, "only looks for the next name", whole=HEAD + '''def next_step(plan, saved):
    if saved["next"] is not None and saved["next"] not in plan:
        raise Changed(saved["next"], None)
    return saved["next"]
''')
wrong(3, "only looks at the next place", whole=HEAD + '''def next_step(plan, saved):
    if saved["next"] is None:
        return None
    i = len(saved["done"])
    code = plan[i] if i < len(plan) else None
    if code != saved["next"]:
        raise Changed(saved["next"], code)
    return code
''')
wrong(3, "only looks at what's done", ("row = [*saved[\"done\"], saved[\"next\"]]", "row = saved[\"done\"]"))
wrong(3, "zip stops early", whole=HEAD + '''def next_step(plan, saved):
    if saved["next"] is None:
        return None
    for a, b in zip([*saved["done"], saved["next"]], plan):
        if a != b:
            raise Changed(a, b)
    return saved["next"]
''')
wrong(3, "a finished job is checked too", ('    if saved["next"] is None:\n        return None\n', ''))
wrong(3, "the names the wrong way round", ("Changed(name, code)", "Changed(code, name)"))
wrong(3, "the last difference", whole=HEAD + '''def next_step(plan, saved):
    if saved["next"] is None:
        return None
    row, bad = [*saved["done"], saved["next"]], None
    for i, name in enumerate(row):
        code = plan[i] if i < len(plan) else None
        if name != code:
            bad = Changed(name, code)
    if bad:
        raise bad
    return saved["next"]
''')
wrong(3, "compares as sets", whole=HEAD + '''def next_step(plan, saved):
    gone = {*saved["done"], saved["next"]} - {*plan, None}
    if gone:
        raise Changed(gone.pop(), None)
    return saved["next"]
''')
wrong(3, "the whole plan has to be the same", whole=HEAD + '''def next_step(plan, saved):
    if saved["next"] is None:
        return None
    row = [*saved["done"], saved["next"]]
    for i in range(max(len(row), len(plan))):
        a = row[i] if i < len(row) else None
        b = plan[i] if i < len(plan) else None
        if a != b:
            raise Changed(a, b)
    return saved["next"]
''')
wrong(3, "takes the plan's step", whole=HEAD + '''def next_step(plan, saved):
    if saved["next"] is None:
        return None
    return plan[len(saved["done"])]
''')
wrong(3, "looks up where the name is", whole=HEAD + '''def next_step(plan, saved):
    if saved["next"] is None:
        return None
    if saved["next"] not in plan:
        raise Changed(saved["next"], None)
    i = plan.index(saved["next"])
    for a, b in zip(saved["done"], plan[:i]):
        if a != b:
            raise Changed(a, b)
    return saved["next"]
''')
right(3, "zip_longest", whole="from itertools import zip_longest\n" + HEAD + '''def next_step(plan, saved):
    row = saved["done"] + [saved["next"]]
    if row[-1] is not None:
        for a, b in zip_longest(row, plan[:len(row)]):
            if a != b:
                raise Changed(a, b)
    return row[-1]
''')
right(3, "slices first", whole=HEAD + '''def next_step(plan, saved):
    row = [*saved["done"], saved["next"]]
    if saved["next"] is None or plan[:len(row)] == row:
        return saved["next"]
    i = 0
    while i < len(plan) and plan[i] == row[i]:
        i += 1
    raise Changed(row[i], plan[i] if i < len(plan) else None)
''')

# ---- Exercise 4: each fault put back, and then some
CALL = "        note = world.model.step(notes)\n"
KEEP = "        notes.append(world.store.keep(claim, n, note))\n"
wrong(4, "pays from the store", ("def pay(asked, world):\n", "def pay(asked, world):\n    asked['amount'] = world.store.load(asked['claim'])[-1]['amount']\n"))
wrong(4, "a new key for every try", ('key = f"refund-{asked[\'claim\']}"', 'import uuid; key = str(uuid.uuid4())'))
wrong(4, "one key for everything", ('key = f"refund-{asked[\'claim\']}"', 'key = "refund"'))
wrong(4, "the time in the key", ('key = f"refund-{asked[\'claim\']}"', 'key = f"refund-{asked[\'claim\']}-{world.clock.now}"'))
wrong(4, "appends", (KEEP, "        notes.append(note)\n        world.store.append(claim, note)\n"))
wrong(4, "keeps, and goes on with its own note", (KEEP, "        world.store.keep(claim, n, note)\n        notes.append(note)\n"))
wrong(4, "looks at the store and then appends", (KEEP, "        if len(world.store.load(claim)) < n:\n            world.store.append(claim, note)\n        notes.append(note)\n"))
wrong(4, "sends the notes back too", ('return {"claim": claim, "amount"', 'return {"claim": claim, "notes": notes, "amount"'))
wrong(4, "tries three times, then lets go", (CALL, '''        for t in range(3):
            try:
                note = world.model.step(notes)
                break
            except Busy:
                if t == 2:
                    raise
                world.clock.sleep(1)
'''))
wrong(4, "waits for the provider inside", (CALL, '''        while True:
            try:
                note = world.model.step(notes)
                break
            except Busy:
                world.clock.sleep(60)
'''))
wrong(4, "the old loop", (CALL, '''        for _ in range(3):
            try:
                note = world.model.step(notes)
                break
            except Busy:
                world.clock.sleep(1)
'''))
wrong(4, "starts from nothing", ("notes = world.store.load(claim)", "notes = []"))
wrong(4, "counts the notes in the store", ("n = len(notes) + 1", "n = len(world.store.load(claim)) + 1"))
wrong(4, "doesn't ask", ('    said = yield "approve", asked\n    if said == "yes":\n        yield "pay", asked', '    yield "pay", asked'))
wrong(4, "pays whatever the answer is", ('    if said == "yes":\n        yield "pay", asked', '    yield "pay", asked'))
wrong(4, "the manager sees the store", ('world.manager.ask(asked["claim"], asked["amount"])', 'world.manager.ask(asked["claim"], world.store.load(asked["claim"])[-1]["amount"] + 1)'))
STEPS = '''def refund(claim):
    amount = None
    while amount is None:
        amount = yield "work_out", claim
    if (yield "approve", [claim, amount]) == "yes":
        yield "pay", [claim, amount]


def work_out(claim, world):
    %s


def approve(value, world):
    return world.manager.ask(*value)


def pay(value, world):
    world.bank.send(*value, f"claim {value[0]}")
'''
right(4, "lists, and a loop that reads the store again", whole=STEPS % '''while True:
        notes = world.store.load(claim)
        if notes and "amount" in notes[-1]:
            return notes[-1]["amount"]
        world.store.keep(claim, len(notes) + 1, world.model.step(notes))''')
right(4, "a step number too", ('return {"claim": claim, "amount"', 'return {"claim": claim, "step": len(notes), "amount"'))
right(4, "the amount in the key", ('key = f"refund-{asked[\'claim\']}"', 'key = f"{asked[\'claim\']}/{asked[\'amount\']}"'))
wrong(4, "the store's pointer, and the last note", whole=answer(4).replace('return {"claim": claim, "amount": notes[-1]["amount"]}', 'return {"claim": claim}').replace('asked["amount"]', 'world.store.load(asked["claim"])[-1]["amount"]'))

# ---- Exercise 5
wrong(5, "the first approval counts", ("asked[-1] if asked", "asked[0] if asked"))
wrong(5, "looks at the history only", ("sorted(histories.keys() | paid.keys())", "sorted(histories)"))
wrong(5, "looks at the bank only", ("sorted(histories.keys() | paid.keys())", "sorted(paid)"))
wrong(5, "not in order", ("sorted(histories.keys() | paid.keys())", "[*histories, *(c for c in paid if c not in histories)]"))
wrong(5, "sorted as text", ("sorted(histories.keys() | paid.keys())", "sorted(histories.keys() | paid.keys(), key=str)"))
wrong(5, "never approved isn't too much", ('amount, why = 0, "never', 'amount, why = sum(sent), "never'))
wrong(5, "too much can go below 0", ("max(0, sum(sent) - amount)", "sum(sent) - amount"))
wrong(5, "only the first payment", ("sum(sent) - amount", "(sent[0] if sent else 0) - amount"))
wrong(5, "counts claims, not wrong ones", ('"approved": fine', '"approved": len(paid) - len(wrong)'))
wrong(5, "another amount before twice", ('''        elif len(sent) > 1:
            why = "paid twice"
        elif not sent:
            why = "not paid"
        else:
            why = "" if sent[0] == amount else "another amount"
''', '''        elif not sent:
            why = "not paid"
        elif sum(sent) != amount:
            why = "another amount"
        else:
            why = "paid twice" if len(sent) > 1 else ""
'''))
wrong(5, "a refusal is a problem", ('0, "never approved" if sent else ""', '0, "never approved"'))
wrong(5, "believes the pay events", ("    fine, too_much, wrong = 0, 0, []\n", "    fine, too_much, wrong = 0, 0, []\n    paid = {c: [e[1] for e in h if e[0] == 'pay'] for c, h in histories.items()}\n"))
wrong(5, "a dictionary of payments", ("    for claim, amount in payments:\n        paid.setdefault(claim, []).append(amount)\n", "    for claim, amount in payments:\n        paid[claim] = [amount]\n"))
wrong(5, "searches the list each time, and any yes will do", ("asked[-1] if asked", "([e for e in asked if e[2] == 'yes'] or asked)[-1] if asked"))
right(5, "one question at a time", whole='''from collections import defaultdict
def audit(histories, payments):
    bank = defaultdict(list)
    for c, a in payments: bank[c].append(a)
    out = {"payments": len(payments), "approved": 0, "too_much": 0, "wrong": []}
    for c in sorted(set(histories) | set(bank)):
        ok = 0
        yes = False
        for name, given, back in histories.get(c, ()):
            if name == "approve":
                yes, ok = back == "yes", given
        total, times = sum(bank[c]), len(bank[c])
        if times and not yes: reason = "never approved"
        elif times > 1: reason = "paid twice"
        elif times and total != ok: reason = "another amount"
        elif yes and not times: reason = "not paid"
        else: reason = None
        out["too_much"] += max(0, total - (ok if yes else 0))
        if reason: out["wrong"].append((c, reason))
        else: out["approved"] += times
    return out
''')
right(5, "sorts at the end", ("in sorted(histories.keys() | paid.keys())", "in {*histories, *paid}"), ('"wrong": wrong}', '"wrong": sorted(wrong)}'))
right(5, "a set that starts empty", ("fine, too_much, wrong = 0, 0, []", "fine = too_much = 0; wrong = list()"))
