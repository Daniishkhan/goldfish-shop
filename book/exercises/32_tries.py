"""Answers to chapter 32's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 32 tries them all."""

# ---- Exercise 1
for n, good in ((0, False), (1, False), (12, False), (21, False), (22, True), (34, True), (35, False), (100, False), (100_000, False)):
    (right if good else wrong)(1, f"{n} tries", ("TRIES = 30", f"TRIES = {n}"))

# ---- Exercise 2
KEY = '''f"lost-parcel:{claim['parcel']}:{claim['decision']}"'''
wrong(2, "a new key each try", ('            return api.pay(key,', '            import uuid\n            return api.pay(str(uuid.uuid4()),'))
wrong(2, "a new key each call", (KEY, '__import__("uuid").uuid4().hex'))
wrong(2, "a key kept in memory", ("def pay_claim", "KEYS = {}\n\n\ndef pay_claim"), (KEY, 'KEYS.setdefault((claim["parcel"], claim["decision"]), str(__import__("uuid").uuid4()))'))
wrong(2, "a key kept on the claim", (KEY, 'claim.setdefault("key", str(__import__("uuid").uuid4()))'))
wrong(2, "the email", (KEY, 'str(claim["email_id"])'))
wrong(2, "the email and the parcel", (KEY, '''f"{claim['email_id']}-{claim['parcel']}"'''))
wrong(2, "the account and the amount", (KEY, '''f"{claim['account']}-{claim['amount']}"'''))
wrong(2, "the parcel only", (KEY, 'claim["parcel"]'))
wrong(2, "the parcel and the amount", (KEY, '''f"{claim['parcel']}-{claim['amount']}"'''))
wrong(2, "the parcel and the try", ("            return api.pay(key,", "            return api.pay(f'{key}-{attempt}',"))
wrong(2, "Python's own hash", (KEY, 'str(hash((claim["parcel"], claim["decision"])))'))
wrong(2, "run together, with nothing between", (KEY, '''f"{claim['parcel']}{claim['decision']}"'''))
wrong(2, "everything in the claim", (KEY, 'str(sorted(claim.items()))'))
wrong(2, "gives up at the first timeout", ("            continue", "            break"))
wrong(2, "never gives up", ("for attempt in range(5):", "while True:"))
wrong(2, "a constant", (KEY, '"lost-parcel"'))
right(2, "decision first", (KEY, '''f"{claim['decision']}/{claim['parcel']}"'''))
right(2, "a tuple's words", (KEY, 'repr((claim["parcel"], claim["decision"]))'))
right(2, "a real digest", (KEY, '__import__("hashlib").sha256(f"{claim[\'parcel\']}|{claim[\'decision\']}".encode()).hexdigest()'))

# ---- Exercise 3
OWN = "min(100, 2 ** (n - 1)) * (0.5 + dice() / 2)"
wrong(3, "refused is retried", ("    if isinstance(error, Refused):\n        return None\n", ""))
wrong(3, "doubles from the wrong place", ("2 ** (n - 1)", "2 ** n"))
wrong(3, "no cap", ("min(100, 2 ** (n - 1))", "2 ** (n - 1)"))
wrong(3, "a straight line", ("2 ** (n - 1)", "n"))
wrong(3, "no jitter", (" * (0.5 + dice() / 2)", ""))
wrong(3, "jitter down to nothing", ("(0.5 + dice() / 2)", "dice()"))
wrong(3, "jitter upwards", ("(0.5 + dice() / 2)", "(1 + dice() / 2)"))
wrong(3, "waits what it was told, and no more", ("wait += error.wait", "wait = error.wait"))
wrong(3, "the longer of the two", ("wait += error.wait", "wait = max(wait, error.wait)"))
wrong(3, "falls over when there's no number", (" and error.wait is not None", ""))
wrong(3, "caps what it was told", ("wait += error.wait", "wait = min(100, wait + error.wait)"))
wrong(3, "no limit", ("None if waited + wait > LIMIT else wait", "wait"))
wrong(3, "looks only at the time so far", ("waited + wait > LIMIT", "waited > LIMIT"))
wrong(3, "at the limit is too late", ("> LIMIT", ">= LIMIT"))
wrong(3, "looks at the limit too early", ("    if isinstance(error, Busy)", "    if waited + wait > LIMIT:\n        return None\n    if isinstance(error, Busy)"), ("None if waited + wait > LIMIT else wait", "wait"))
wrong(3, "a new error is a no", ("isinstance(error, Refused)", "not isinstance(error, (Busy, TimeoutError))"))
wrong(3, "0 in place of None", ("        return None\n", "        return 0\n"))
right(3, "jitter written another way", ("(0.5 + dice() / 2)", "(1 + dice()) / 2"))
right(3, "with getattr, and an if", ("    if isinstance(error, Busy) and error.wait is not None:\n        wait += error.wait\n", '    wait += getattr(error, "wait", None) or 0\n'))
right(3, "a range to pick from", ("    wait = " + OWN + "\n", "    top = min(100, 2 ** min(n - 1, 7))\n    wait = top / 2 + (top - top / 2) * dice()\n"))

# ---- Exercise 4
READ = '''        amount = step(
            "read",
            lambda: model.read_amount(claim["email"]),
            hours=1)
'''
PAY = '''        payment = step(
            "pay",
            lambda: api.pay(key, account, amount),
            hours=20, never_retry=(Refused,))
'''
BOOK = '''    step(
        "book",
        lambda: books.record(parcel, payment, amount))
'''
CHECK4 = '''    if amount > claim["declared"]:
        return to_a_person("check")
'''
wrong(4, "the model isn't in a step", (READ, '        amount = model.read_amount(claim["email"])\n'))
wrong(4, "reading has no limit", (READ, READ.replace("            hours=1)", "            )")))
wrong(4, "reading gets 20 hours", (READ, READ.replace("hours=1)", "hours=20)")))
wrong(4, "key from the email", ('f"lost-parcel:{parcel}"', '''f"{claim['email_id']}"'''))
wrong(4, "key from the parcel and the email", ('f"lost-parcel:{parcel}"', '''f"{parcel}-{claim['email_id']}"'''))
wrong(4, "key from the account and the amount", ('f"lost-parcel:{parcel}"', 'f"{account}-{amount}"'))
wrong(4, "a random key", ('f"lost-parcel:{parcel}"', '__import__("uuid").uuid4().hex'))
wrong(4, "a new key for each try", ("api.pay(key, account", 'api.pay(__import__("uuid").uuid4().hex, account'))
wrong(4, "paying has no limit", ("hours=20, never", "never"))
wrong(4, "30 hours", ("hours=20", "hours=30"))
wrong(4, "10 hours", ("hours=20", "hours=10"))
wrong(4, "a no is retried", (", never_retry=(Refused,)", ""))
wrong(4, "every error is a no", ("never_retry=(Refused,)", "never_retry=(Exception,)"))
wrong(4, "a timeout is a no", ("never_retry=(Refused,)", "never_retry=(Refused, TimeoutError)"))
wrong(4, "unknown is written down as not paid", ('        no = isinstance(failed.cause, Refused)\n', '        no = isinstance(failed.cause, Refused)\n        books.record(parcel, "not paid", 0)\n'))
wrong(4, "everything that fails is refused", ('"refused" if no else "unknown"', '"refused"'))
wrong(4, "everything that fails is unknown", ('"refused" if no else "unknown"', '"unknown"'))
wrong(4, "pays and books in one step", (PAY, PAY.replace("lambda: api.pay(key, account, amount)", "lambda: books.record(parcel, api.pay(key, account, amount), amount)")), (BOOK, ""))
wrong(4, "the same, without a limit", (PAY, '        step("pay", lambda: books.record(parcel, api.pay(key, account, amount), amount), never_retry=(Refused,))\n'), (BOOK, ""))
wrong(4, "booking gives up after a day", ("payment, amount))\n", "payment, amount), hours=24)\n"))
wrong(4, "booking isn't in a step", (BOOK, "    books.record(parcel, payment, amount)\n"))
wrong(4, "never books", (BOOK, ""))
wrong(4, "books before it pays", ('    key = f"lost', '    step("book", lambda: books.record(parcel, "?", amount))\n    key = f"lost'), (BOOK, ""))
wrong(4, "no check", (CHECK4, ""))
wrong(4, "checks after paying", (CHECK4, ""), (BOOK, CHECK4 + BOOK))
wrong(4, "exactly what was declared is too much", ('amount > claim["declared"]', 'amount >= claim["declared"]'))
wrong(4, "cuts the amount down", (CHECK4, '    amount = min(amount, claim["declared"])\n'))
wrong(4, "its own loop inside the step", (PAY, PAY.replace("lambda: api.pay(key, account, amount)", "five")), ("    try:\n        payment", '''    def five():
        for attempt in range(5):
            try:
                return api.pay(key, account, amount)
            except TimeoutError as error:
                last = error
        raise last

    try:
        payment'''))
wrong(4, "doesn't tell a person", ("        people[parcel] = why\n", ""))
wrong(4, "lets the failure out", ('        return to_a_person("refused" if no else "unknown")', "        raise"))
right(4, "a step for each branch, and other names", ('"read",', '"what it is worth",'), ('"book",', '"tell the books",'))
right(4, "never_retry as a list, and a check on the cause's name", ("(Refused,)", "[Refused]"), ("isinstance(failed.cause, Refused)", 'type(failed.cause).__name__ == "Refused"'))
right(4, "23 hours", ("hours=20", "hours=23"))
right(4, "the check is in the reading step", (READ + '''    except StepFailed:
        return to_a_person("unread")
''' + CHECK4, '''        amount = step("read", lambda: (lambda a: a if a <= claim["declared"] else None)(model.read_amount(claim["email"])), hours=1)
    except StepFailed:
        return to_a_person("unread")
    if amount is None:
        return to_a_person("check")
'''))

# ---- Exercise 5
INSERT5 = answer(5)[answer(5).index("    new = "):answer(5).index("    if not new:")]
wrong(5, "looks, and then writes", (INSERT5, '''    new = db.execute("SELECT 1 FROM requests WHERE key = ?", (key,)).fetchone() is None
    if new:
        db.execute("INSERT OR REPLACE INTO requests (key, account, amount, state) VALUES (?, ?, ?, 'started')", (key, account, amount))
'''))
wrong(5, "looks, and then a plain insert", (INSERT5, '''    new = db.execute("SELECT 1 FROM requests WHERE key = ?", (key,)).fetchone() is None
    if new:
        db.execute("INSERT INTO requests (key, account, amount, state) VALUES (?, ?, ?, 'started')", (key, account, amount))
'''))
wrong(5, "sends, and then writes", whole='''class Refused(Exception):
    pass


def pay(db, key, account, amount, send):
    old = db.execute("SELECT account, amount, state, answer FROM requests WHERE key = ?", (key,)).fetchone()
    if old:
        return tuple(old[2:]) if old[:2] == (account, amount) else ("mismatch", None)
    try:
        result = ("paid", send(account, amount))
    except Refused as error:
        result = ("refused", str(error))
    db.execute("INSERT OR IGNORE INTO requests VALUES (?, ?, ?, ?, ?)", (key, account, amount, *result))
    return result
''')
wrong(5, "a dict", whole='''class Refused(Exception):
    pass


SEEN = {}


def pay(db, key, account, amount, send):
    if key not in SEEN:
        SEEN[key] = ("paid", send(account, amount))
    return SEEN[key]
''')
wrong(5, "doesn't compare", ('        if asked != [account, amount]:\n            return ("mismatch", None)\n', ""))
wrong(5, "compares only the amount", ("asked != [account, amount]", "asked[1] != amount"))
wrong(5, "compares only the account", ("asked != [account, amount]", "asked[0] != account"))
wrong(5, "a mismatch writes over the row", ("ON CONFLICT (key) DO NOTHING", "ON CONFLICT (key) DO UPDATE SET amount = excluded.amount"))
wrong(5, "a no is forgotten", ('        result = ("refused", str(error))\n', '        db.execute("DELETE FROM requests WHERE key = ?", (key,))\n        return ("refused", str(error))\n'))
wrong(5, "a no isn't caught", ("except Refused as error", "except ZeroDivisionError as error"))
wrong(5, "every error is a no", ("except Refused as error", "except Exception as error"))
wrong(5, "a strange error frees the key", ('        result = ("refused", str(error))\n', '        result = ("refused", str(error))\n    except Exception:\n        db.execute("DELETE FROM requests WHERE key = ?", (key,))\n        raise\n'))
wrong(5, "never saves the answer", ("(*result, key))\n", '("started", None, key))\n'))
wrong(5, "sends again if it isn't finished", ("        return (state, answer)\n", '        if state != "started":\n            return (state, answer)\n'))
wrong(5, "says paid for all that it has seen", ("        return (state, answer)\n", '        return ("paid", answer)\n'))
right(5, "lets the database complain", (INSERT5, '''    import sqlite3
    try:
        db.execute("INSERT INTO requests (key, account, amount, state) VALUES (?, ?, ?, 'started')", (key, account, amount))
        new = True
    except sqlite3.IntegrityError:
        new = False
'''))
right(5, "INSERT OR IGNORE", ("INSERT INTO", "INSERT OR IGNORE INTO"), ("        ON CONFLICT (key) DO NOTHING\n", ""))
right(5, "RETURNING", ("DO NOTHING\n", "DO NOTHING RETURNING key\n"), (").rowcount == 1", ").fetchone() is not None"))

# ---- Exercise 6
wrong(6, "the last payment wins", ('got[p["parcel"]] += p["amount"]', 'got[p["parcel"]] = p["amount"]'))
wrong(6, "looks only at parcels with a payment", ("dict.fromkeys(approved, 0)", '{p["parcel"]: 0 for p in payments}'), ("for parcel in approved}", "for parcel in got if parcel in approved}"))
wrong(6, "zero gaps too", ("if g > 0", "if g >= 0"))
wrong(6, "too little, with a minus", ("{k: -g for", "{k: g for"))
wrong(6, "parcels, not IDs", ('not_approved.append(p["id"])', 'not_approved.append(p["parcel"])'))
wrong(6, "not approved isn't counted as sent", ('sum(p["amount"] for p in payments)', "sum(got.values())"))
wrong(6, "not sorted", ("sorted(not_approved)", "not_approved"))
wrong(6, "booked the wrong way round", ("sorted(ids - set(booked))", "sorted(set(booked) - ids)"))
wrong(6, "all differences in one", ("sorted(ids - set(booked))", "sorted(ids ^ set(booked))"))
wrong(6, "counts, and no names", ("sorted(ids - set(booked))", "len(ids - set(booked))"))
wrong(6, "only approved ones can be missing from the books", ('{p["id"] for p in payments}', '{p["id"] for p in payments if p["parcel"] in approved}'))
wrong(6, "how much they got, not how much too much", ("{k: g for k, g in gap.items() if g > 0}", "{k: got[k] for k, g in gap.items() if g > 0}"))
wrong(6, "takes payments off approved", ("got = dict.fromkeys(approved, 0)", 'got = dict.fromkeys(approved, 0)\n    approved["PX-1"] = approved.get("PX-1", 0) + 0 * len(payments) + (1 if len(payments) == 8 else 0)'))
right(6, "with Counter", ("got = dict.fromkeys(approved, 0)", "from collections import Counter\n    got = Counter()"))
right(6, "lists and loops", ("sorted(ids - set(booked))", 'sorted(p["id"] for p in payments if p["id"] not in booked)'))
