"""Answers to chapter 19's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 19 tries them all."""

# ---- Exercise 1
A1 = "MAX_AGE = 90"
for days in (0, 7, 29, 30, 89, 365, 1000):
    (wrong)(1, f"{days} days", (A1, f"MAX_AGE = {days}"))
right(1, "120 days", (A1, "MAX_AGE = 120"))
wrong(1, "180 days", (A1, "MAX_AGE = 180"))
right(1, "three months, written out", (A1, "MAX_AGE = 3 * 30"))

# ---- Exercise 2
KEY = '(n["said"], n["written"])'
wrong(2, "only the day it was said", (KEY, 'n["said"]'))
wrong(2, "written first", (KEY, '(n["written"], n["said"])'))
wrong(2, "newest first", (KEY + ")", KEY + ", reverse=True)"))
wrong(2, "no sorting", whole='def current(notes):\n    return {n["about"]: n["value"] for n in notes}\n')
wrong(2, "sorts the list itself", whole='def current(notes):\n    notes.sort(key=lambda n: (n["said"], n["written"]))\n    return {n["about"]: n["value"] for n in notes}\n')
wrong(2, "one winner for everything", whole='def current(notes):\n    if not notes:\n        return {}\n    n = max(notes, key=lambda n: (n["said"], n["written"]))\n    return {n["about"]: n["value"]}\n')
wrong(2, "keeps the first of the day", whole='def current(notes):\n    best = {}\n    for n in sorted(notes, key=lambda n: n["written"]):\n        if n["about"] not in best or n["said"] > best[n["about"]]["said"]:\n            best[n["about"]] = n\n    return {a: n["value"] for a, n in best.items()}\n')
right(2, "a loop with >=", whole='def current(notes):\n    best = {}\n    for n in sorted(notes, key=lambda n: n["written"]):\n        if n["about"] not in best or n["said"] >= best[n["about"]]["said"]:\n            best[n["about"]] = n\n    return {a: n["value"] for a, n in best.items()}\n')
right(2, "max for each subject", whole='def current(notes):\n    subjects = {n["about"] for n in notes}\n    return {a: max((n for n in notes if n["about"] == a), key=lambda n: n["said"] + n["written"])["value"] for a in subjects}\n')
right(2, "sorts twice", whole='def current(notes):\n    ordered = sorted(sorted(notes, key=lambda n: n["written"]), key=lambda n: n["said"])\n    return {n["about"]: n["value"] for n in ordered}\n')

# ---- Exercise 3
wrong(3, "whoever said it", (' in call["turns"]\n            if who == "customer"]', ' in call["turns"]]'))
wrong(3, "joins the turns", ("if not any(quote in words for words in said):", 'if quote not in tidy(" ".join(said)):'))
wrong(3, "no subjects", ('        if note["about"] not in SUBJECTS:\n            continue\n', ""))
wrong(3, "doesn't look at the value", ("if not value.strip() or value not in quote:", "if not value.strip():"))
wrong(3, "an empty value is fine", ("if not value.strip() or value not in quote:", "if value not in quote:"))
wrong(3, "strips after the test", ("if not value.strip() or", 'if not note["value"] or'))
wrong(3, "doesn't look for the quote", ("        if not any(quote in words for words in said):\n            continue\n", ""))
wrong(3, "looks for the value in the turn", ("any(quote in words", "any(value in words"))
wrong(3, "case matters", ("words.lower())", "words)"))
TIDY = '''    found = re.findall(r"\\w+", words.lower())
    return f" {' '.join(found)} "'''
wrong(3, "spaces matter", (TIDY, "    return words.lower()"))
wrong(3, "pieces of words", (TIDY, '    return " ".join(words.lower().split())'))
wrong(3, "doesn't keep the quote", ('            "quote": note["quote"],\n', ""))
wrong(3, "the model's customer", ('"customer": call["customer"]', '"customer": note.get("customer", call["customer"])'))
wrong(3, "the model's day", ('"day": call["day"]', '"day": note.get("day", call["day"])'))
wrong(3, "stops at the first bad one", ("            continue\n", "            break\n"))
wrong(3, "gives back the whole note", ('kept.append({\n            "customer": call["customer"],\n            "about": note["about"],\n            "value": note["value"],\n            "quote": note["quote"],\n            "day": call["day"],\n        })', 'kept.append({**note, "customer": call["customer"], "day": call["day"]})'))
wrong(3, "the tidied value", ('"value": note["value"]', '"value": value.upper()'))
right(3, "in one go", whole=answer(3)[:answer(3).index("def keep")] + '''def keep(proposed, call):
    turns = [tidy(w) for who, w in call["turns"] if who != "assistant"]
    def ok(n):
        v, q = tidy(n["value"]), tidy(n["quote"])
        return n["about"] in SUBJECTS and v.strip() != "" and v in q and any(q in t for t in turns)
    return [dict(customer=call["customer"], about=n["about"], value=n["value"], quote=n["quote"], day=call["day"]) for n in proposed if ok(n)]
''')
right(3, "with a set of flags", ("if not value.strip() or value not in quote:", "if len(value) < 3 or quote.find(value) < 0:"))
right(3, "a loop with for and else", ("        if not any(quote in words for words in said):\n            continue\n", "        for words in said:\n            if quote in words:\n                break\n        else:\n            continue\n"))

# ---- Exercise 4: each fault of the pull request, put back
wrong(4, "reading makes it young", ('        facts[note["about"]]', '        note["day"] = today\n        facts[note["about"]]'))
wrong(4, "the oldest wins", ('facts[note["about"]] = note["value"]', 'facts.setdefault(note["about"], note["value"])'))
wrong(4, "the one that was written last wins", ('sorted(db.notes, key=lambda n: n["day"])', "db.notes"))
wrong(4, "the model's customer", ('"customer": customer,', '"customer": found["customer"],'))
wrong(4, "no check", ("            if not supported(found, turns):\n                continue\n", ""))
wrong(4, "any subject", ('            if found["about"] not in SUBJECTS:\n                continue\n', ""))
wrong(4, "no billing", ('    facts["plan"] = db.billing[customer]\n', ""))
wrong(4, "billing only if there's no note", ('facts["plan"] = db.billing[customer]', 'facts.setdefault("plan", db.billing[customer])'), ('            if found["about"] not in SUBJECTS:\n                continue\n', ""))
wrong(4, "forget leaves the calls", ('    db.calls = [call for call in db.calls\n                if call["customer"] != customer]\n', ""))
wrong(4, "forget leaves no mark", ("    db.forgotten[customer] = today\n", ""))
wrong(4, "the mark leaves out today", ('        > db.forgotten', '        >= db.forgotten'))
MARK = '''    db.calls = [
        call for call in db.calls if call["day"]
        > db.forgotten.get(call["customer"], date.min)]
'''
wrong(4, "never listens to them again", (MARK, '    db.calls = [c for c in db.calls if c["customer"] not in db.forgotten]\n'))
wrong(4, "skips a late call, and keeps it", (MARK, ""), ('        customer, turns =', '        if call["day"] <= db.forgotten.get(call["customer"], date.min):\n            continue\n        customer, turns ='))
wrong(4, "forgets everyone", ('db.calls = [call for call in db.calls\n                if call["customer"] != customer]', "db.calls = []"))
wrong(4, "29 days", ("today - note[\"day\"] > MAX_AGE", "today - note[\"day\"] >= MAX_AGE"))
wrong(4, "a year", ("days=30", "days=365"))
wrong(4, "reads every call again", ('        call["read"] = True\n', ""))
wrong(4, "deletes old notes while reading", ("    facts = {}\n", '    facts = {}\n    db.notes = [n for n in db.notes if n["day"] >= today]\n'))
wrong(4, "sorts newest first", ('key=lambda n: n["day"])', 'key=lambda n: n["day"], reverse=True)'))
right(4, "throws them out afterwards", (MARK, ""), ('        customer, turns =', '        if call["day"] <= db.forgotten.get(call["customer"], date.min):\n            continue\n        customer, turns ='), ('        call["read"] = True\n', '        call["read"] = True\n' + MARK))
right(4, "one if", ('            if found["about"] not in SUBJECTS:\n                continue\n            if not supported(found, turns):\n                continue\n', '            if found["about"] not in SUBJECTS or not supported(found, turns):\n                continue\n'))
right(4, "deletes in place", ('    db.calls = [call for call in db.calls\n                if call["customer"] != customer]\n', '    for call in list(db.calls):\n        if call["customer"] == customer:\n            db.calls.remove(call)\n'))
right(4, "empties late calls", (MARK, ""), ('        customer, turns =', '        if call["day"] <= db.forgotten.get(call["customer"], date.min):\n            call["read"] = True\n            call["turns"] = []\n            continue\n        customer, turns ='))

# ---- Exercise 5
wrong(5, "any subject", ("about not in LIMITS or ", ""), ("for about, limit in LIMITS.items():", "for about, limit in {**LIMITS, 'plan': 30}.items():"))
wrong(5, "no mark", ("        self.forgotten[customer] = max(\n            today, self.forgotten.get(customer, date.min))\n", ""))
wrong(5, "the mark leaves out today", ("said <= until", "said < until"))
wrong(5, "never listens again", ("said <= until", "customer in self.forgotten"))
wrong(5, "only marks customers with notes", ("        self.forgotten[customer] = max(\n            today, self.forgotten.get(customer, date.min))\n", "        if gone:\n            self.forgotten[customer] = today\n"))
wrong(5, "the one written last wins", ("return sorted(told, key=lambda pair: pair[0])", "return told"))
wrong(5, "sorts by value too", ("return sorted(told, key=lambda pair: pair[0])", "return sorted(told)"))
wrong(5, "newest first", ("key=lambda pair: pair[0])", "key=lambda pair: pair[0], reverse=True)"))
wrong(5, "one limit for all", ("days > limit", "days > 365"))
wrong(5, "asks a day early", ("days > limit", "days >= limit"))
wrong(5, "leaves out the old ones", ('found[about] = (value, "ask" if old else "use")', 'if not old:\n                    found[about] = (value, "use")'))
wrong(5, "sees the future", ("\n                    if said <= today]", "]"))
wrong(5, "everyone's notes", ("if who == customer and what == about", "if what == about"))
wrong(5, "hides them, and keeps them", ("self.notes = kept", "self.hidden = self.notes\n        self.notes = kept"))
wrong(5, "counts what's left", ("return gone", "return len(kept)"))
wrong(5, "shared between stores", ("class Notes:\n    def __init__(self):\n        self.notes = []\n", "class Notes:\n    notes = []\n\n    def __init__(self):\n"), ("self.notes = kept", "self.notes[:] = kept"))
wrong(5, "keeps only the newest", ("        self.notes.append(", "        self.notes = [n for n in self.notes if n[:2] != (customer, about)]\n        self.notes.append("))
right(5, "a dict of lists", whole='''from datetime import date

LIMITS = {"language": 730, "modem": 365, "visits": 90}


class Notes:
    def __init__(self):
        self.by, self.gone = {}, {}

    def write(self, customer, about, value, said):
        if about not in LIMITS or (customer in self.gone and said <= self.gone[customer]):
            return False
        self.by.setdefault(customer, {}).setdefault(about, []).append((said, value))
        return True

    def history(self, customer, about):
        return sorted(self.by.get(customer, {}).get(about, []), key=lambda x: x[0])

    def find(self, customer, today):
        out = {}
        for about in self.by.get(customer, {}):
            past = [x for x in self.history(customer, about) if x[0] <= today]
            if past:
                out[about] = (past[-1][1], "use" if (today - past[-1][0]).days <= LIMITS[about] else "ask")
        return out

    def forget(self, customer, today):
        self.gone[customer] = today
        return sum(map(len, self.by.pop(customer, {}).values()))
''')
right(5, "SQLite", whole='''import sqlite3
from datetime import date

LIMITS = {"language": 730, "modem": 365, "visits": 90}


class Notes:
    def __init__(self):
        self.db = sqlite3.connect(":memory:", isolation_level=None)
        self.db.execute("CREATE TABLE notes (id INTEGER PRIMARY KEY, customer INT, about TEXT, value TEXT, said TEXT)")
        self.db.execute("CREATE TABLE forgotten (customer INT PRIMARY KEY, day TEXT)")

    def write(self, customer, about, value, said):
        row = self.db.execute("SELECT day FROM forgotten WHERE customer = ?", (customer,)).fetchone()
        if about not in LIMITS or row and said.isoformat() <= row[0]:
            return False
        self.db.execute("INSERT INTO notes (customer, about, value, said) VALUES (?, ?, ?, ?)", (customer, about, value, said.isoformat()))
        return True

    def history(self, customer, about):
        rows = self.db.execute("SELECT said, value FROM notes WHERE customer = ? AND about = ? ORDER BY said, id", (customer, about))
        return [(date.fromisoformat(d), v) for d, v in rows]

    def find(self, customer, today):
        out = {}
        for about in LIMITS:
            for said, value in self.history(customer, about):
                if said <= today:
                    out[about] = (value, "use" if (today - said).days <= LIMITS[about] else "ask")
        return out

    def forget(self, customer, today):
        self.db.execute("INSERT OR REPLACE INTO forgotten VALUES (?, ?)", (customer, today.isoformat()))
        return self.db.execute("DELETE FROM notes WHERE customer = ?", (customer,)).rowcount
''')
right(5, "sorts as it writes", ("        self.notes.append((customer, about, said, value))\n", "        self.notes.append((customer, about, said, value))\n        self.notes.sort(key=lambda n: n[2])\n"))
