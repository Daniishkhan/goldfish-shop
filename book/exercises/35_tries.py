"""Answers to chapter 35's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 35 tries them all."""

# ---- Exercise 1
for n in (10, 22, 25, 31, 60, 190, 0):
    wrong(1, f"{n} minutes", ("FREEZE_MINUTES = 28", f"FREEZE_MINUTES = {n}"))
for n in (26, 30):
    right(1, f"{n} minutes", ("FREEZE_MINUTES = 28", f"FREEZE_MINUTES = {n}"))

# ---- Exercise 2
TAKE = '''        if self.reader is None:
            self.reader = who
        return self.reader
'''
wrong(2, "take always takes", (TAKE, "        self.reader = who\n        return who\n"))
wrong(2, "take returns who asked", (TAKE, "        if self.reader is None:\n            self.reader = who\n        return who\n"))
wrong(2, "take returns nothing", (TAKE, "        if self.reader is None:\n            self.reader = who\n"))
wrong(2, "take returns True or False", (TAKE, "        if self.reader is None:\n            self.reader = who\n        return self.reader == who\n"))
wrong(2, "both of them write", ("        return {\n", "        if self.reader is None:\n            self.reader = who\n        return {\n"))
wrong(2, "page calls take", ("        return {\n", "        self.take(who)\n        return {\n"))
wrong(2, "page notes the last look", ("        return {\n", "        self.seen_by = who\n        return {\n"))
wrong(2, "yours is always True", ("self.reader == who", "True"))
wrong(2, "yours is True when it's free", ("self.reader == who", "self.reader in (None, who)"))
wrong(2, "page guesses the reader", ('"reader": self.reader,', '"reader": self.reader or who,'))
wrong(2, "take raises for the second", (TAKE, "        if self.reader not in (None, who):\n            raise ValueError(self.reader)\n        self.reader = who\n        return who\n"))
wrong(2, "take does nothing", (TAKE, "        return self.reader\n"))
right(2, "with or", (TAKE, "        self.reader = self.reader or who\n        return self.reader\n"))
right(2, "an early return", (TAKE, "        if self.reader:\n            return self.reader\n        self.reader = who\n        return who\n"))

# ---- Exercise 3
wrong(3, "the last one counts", ("for name, value in history:", "for name, value in reversed(history):"))
wrong(3, "no deadline in outcome", ('("approve", "refuse", "deadline")', '("approve", "refuse")'))
wrong(3, "a yes beats a no", ("    for name, value in history:", '    for name, value in history:\n        if name == "approve":\n            return (name, value)\n    for name, value in history:'))
wrong(3, "any row decides", ('if name in ("approve", "refuse", "deadline"):', "if name:"))
wrong(3, "only looks at the last row", ("    for name, value in history:", "    for name, value in history[-1:]:"))
wrong(3, "returns only the name", ("return (name, value)", "return name"))
wrong(3, "always adds", ("    if outcome(history) is None:\n        history.append((name, who))", "    history.append((name, who))"))
wrong(3, "returns what was sent", ("        history.append((name, who))\n    return outcome(history)", "        history.append((name, who))\n    return (name, who)"))
wrong(3, "returns None when it's late", ("        history.append((name, who))\n    return outcome(history)", "        history.append((name, who))\n        return (name, who)\n    return None"))
wrong(3, "the timer always writes", ('return answer(history, "deadline", None)', 'history.append(("deadline", None))\n    return outcome(history)'))
wrong(3, "the timer writes a no", ('"deadline", None)', '"refuse", None)'))
wrong(3, "silence is a yes", ('answer(history, "deadline", None)', 'answer(history, "approve", None)'))
wrong(3, "the timer returns nothing", ("return answer(history, \"deadline\", None)", "answer(history, \"deadline\", None)"))
wrong(3, "works on a copy", ("    if outcome(history) is None:\n        history.append((name, who))", "    if outcome(history) is None:\n        history = history + [(name, who)]"))
wrong(3, "undecided only when it's empty", ("if outcome(history) is None:", "if not history:"))
right(3, "with next", whole='''DECIDES = {"approve", "refuse", "deadline"}


def outcome(history):
    return next((row for row in history if row[0] in DECIDES), None)


def answer(history, name, who):
    decided = outcome(history)
    if decided:
        return decided
    history.append((name, who))
    return name, who


def time_is_up(history):
    decided = outcome(history)
    if not decided:
        decided = ("deadline", None)
        history += [decided]
    return decided
''')
right(3, "a list, and the first of it", ("    for name, value in history:\n        if name in (\"approve\", \"refuse\", \"deadline\"):\n            return (name, value)\n    return None", "    found = [r for r in history if r[0] in (\"approve\", \"refuse\", \"deadline\")]\n    return found[0] if found else None"))
right(3, "the timer checks for itself", ('return answer(history, "deadline", None)', 'if outcome(history) is None:\n        history.append(("deadline", None))\n    return outcome(history)'))

# ---- Exercise 4. First each fault from the review, put back by itself
wrong(4, "the yes isn't compared", ("        if shown != self.fees:\n            raise Refused(f\"it's ${len(self.fees) * 60} now\")\n", ""))
wrong(4, "it only compares the amount paid later", ("if shown != self.fees:", "if len(shown) > len(self.fees):"))
wrong(4, "it pays what's there now", ("len(self.approved) * 60", "len(self.fees) * 60"))
wrong(4, "the copy is the same list", ("self.approved = list(shown)", "self.approved = self.fees"))
wrong(4, "a new key each time", ('f"refund-{self.case}"', "str(__import__('uuid').uuid4())"))
wrong(4, "one key for all", ('f"refund-{self.case}"', '"refund"'))
wrong(4, "the key has the amount in it", ('f"refund-{self.case}"', 'f"refund-{self.case}-{amount}"'))
wrong(4, "silence is a yes", ('self.answer or "no"', 'self.answer or "yes"'))
wrong(4, "silence beats a yes", ('self.answer = self.answer or "no"', 'self.answer = "no"'))
wrong(4, "a no after a yes", ("    def check_refuse(self, by):\n        if self.answer:", "    def check_refuse(self, by):\n        if self.answer == \"no\":"))
wrong(4, "a yes after a no", ("        self.check_refuse(by)\n", '        if self.answer == "yes":\n            raise Refused("twice")\n'))
wrong(4, "yes isn't checked for an answer", ("        self.check_refuse(by)\n", ""))
wrong(4, "fees twice", ("            if fee not in self.fees:\n                self.fees.append(fee)", "            self.fees.append(fee)"))
wrong(4, "a message with any old fee is dropped", ("        for fee in fees:\n            if fee not in self.fees:\n                self.fees.append(fee)", "        if not set(fees) & set(self.fees):\n            self.fees += fees"))
wrong(4, "page still writes", ('        return {"fees": list', '        self.reader = self.reader or who\n        return {"fees": list'))
wrong(4, "open: the last one has it", ("self.reader = self.reader or who", "self.reader = who"))
wrong(4, "no open", ("    def open(self, who):  # a signal\n        self.reader = self.reader or who\n", "    def open(self, who):\n        pass\n"))
wrong(4, "it refuses after writing", ("    def check_approve(self, by, shown):\n        self.check_refuse(by)\n        if shown != self.fees:\n            raise Refused(f\"it's ${len(self.fees) * 60} now\")\n\n    def approve(self, by, shown):  # an update\n",
      "    def approve(self, by, shown):  # an update\n        self.check_refuse(by)\n        if shown != self.fees:\n            raise Refused('changed')\n"))
wrong(4, "the check writes the answer", ("        if shown != self.fees:\n", "        self.answer = \"yes\"\n        self.approved = list(shown)\n        if shown != self.fees:\n"))
wrong(4, "freezes the case at the yes, and drops nothing before", ("        for fee in fees:\n", "        if self.reader:\n            return\n        for fee in fees:\n"), ("self.reader or who\n", "self.reader or who\n        self.fees = []\n"))
right(4, "a set for the comparison", ("if shown != self.fees:", "if set(shown) != set(self.fees):"))
right(4, "keeps the amount and not the list", ("self.approved = list(shown)", "self.approved = len(shown) * 60"), ("len(self.approved) * 60", "self.approved"))
right(4, "new lists, and no changes in place", ("        for fee in fees:\n            if fee not in self.fees:\n                self.fees.append(fee)", "        self.fees = self.fees + [f for f in fees if f not in self.fees]"), ("self.approved = list(shown)", "self.approved = shown"))
right(4, "after the yes, new fees are left out", ("        for fee in fees:\n", "        if self.answer:\n            return\n        for fee in fees:\n"))

# ---- Exercise 5
wrong(5, "two yeses from one person", ("        if who in self.people:\n            raise Refused(\"you've said yes already\")\n", ""))
wrong(5, "1,000 needs two", ("> 1000", ">= 1000"))
wrong(5, "always two", ("2 if self.proposal[\"amount\"] > 1000 else 1", "2"))
wrong(5, "always one", ("2 if self.proposal[\"amount\"] > 1000 else 1", "1"))
wrong(5, "a change keeps the yeses", ("            self.people = []\n", ""))
wrong(5, "any change starts again", ("if proposal != self.proposal:", "if True:"))
wrong(5, "only a new amount starts again", ("            self.people = []\n", "            if proposal['amount'] != old['amount']:\n                self.people = []\n"), ("            self.proposal = proposal\n", "            old, self.proposal = self.proposal, proposal\n"))
wrong(5, "only compares the amount", ("if shown != self.proposal:", 'if shown["amount"] != self.proposal["amount"]:'))
wrong(5, "doesn't compare", ("        if shown != self.proposal:\n            raise Refused(\"it has changed since you read it\")\n", ""))
wrong(5, "a change after the decision", ('        if self.next_step() != "wait":\n            return\n', ""))
wrong(5, "a change opens a refused case", ('        if self.next_step() != "wait":\n            return\n', "        if len(self.people) >= 2:\n            return\n"), ("            self.people = []\n", "            self.people = []\n            self.refused = False\n"))
wrong(5, "yes after the decision", ("        self.check_no(who)\n", ""))
wrong(5, "no after the decision", ("        if self.next_step() != \"wait\":\n            raise Refused(\"this case is decided\")", "        pass"), ("        self.check_no(who)\n", "        if self.next_step() != \"wait\":\n            raise Refused('decided')\n"))
wrong(5, "two people have to say no", ("        self.refused = True\n", "        self.nos = getattr(self, 'nos', 0) + 1\n        self.refused = self.nos > 1\n"))
wrong(5, "refuses in yes, not in check_yes", ("        self.people.append(who)", "        if who in self.people:\n            raise Refused('twice')\n        self.people.append(who)"), ("        if who in self.people:\n            raise Refused(\"you've said yes already\")\n", ""))
wrong(5, "pays only the amount", ('("pay", self.proposal)', '("pay", self.proposal["amount"])'))
right(5, "a set of people", ("self.people = []\n        self.refused", "self.people = set()\n        self.refused"), ("            self.people = []\n", "            self.people = set()\n"), ("self.people.append(who)", "self.people.add(who)"))
right(5, "keeps who said yes to what", whole='''class Refused(Exception):
    pass


class Approval:
    def __init__(self, proposal):
        self.now, self.said, self.stopped = proposal, [], False

    def people(self):
        return {who for who, what in self.said}

    def next_step(self):
        if self.stopped:
            return "close"
        enough = len(self.people()) >= (1 if self.now["amount"] <= 1000 else 2)
        return ("pay", self.now) if enough else "wait"

    def open_or_refuse(self):
        if self.next_step() != "wait":
            raise Refused("decided")

    def change(self, proposal):
        if self.next_step() != "wait":
            return
        self.now = proposal
        self.said = [(who, what) for who, what in self.said if what == proposal]

    def check_yes(self, who, shown):
        self.open_or_refuse()
        if who in self.people() or shown != self.now:
            raise Refused("no")

    def yes(self, who, shown):
        self.said.append((who, shown))

    def check_no(self, who):
        self.open_or_refuse()

    def no(self, who):
        self.stopped = True
''')
right(5, "keeps the decision", ("        self.people.append(who)", "        self.people += [who]"))
