# Exercise 51.4: Fix the pull request (about 30 minutes)
#
# This is Monday's job from "Read this code". It gets last week's flagged conversations
# and makes tests of them. `suite` is the list of tests, and it's in a repo that 60
# engineers can read. So can they read the tickets in `tracker`.
#
# A flagged conversation, or `trace`, has `question`, `lookup` (the customer's bills as
# they were that day), `answer` (what the assistant said), `group`, `account`, and
# `private`, a list of everything in it that belongs to the customer.
#
# These are ready to use, below the line. Read what each one says about itself.
#
# - `sample(flagged, each, rng)`
# - `people.right_answer(trace)`
# - `scrub(task, private, rng)`
#
# What's wanted:
#
# - Take up to 10 from each group.
# - If the assistant was right after all, leave the conversation out.
# - A task has three keys, `question`, `lookup` and `must_say`, and nothing of the
#   customer's in any of them.
# - Try each task on `old`, the version that failed, up to eight times. If it fails at
#   least once, it goes into `suite`, and a ticket goes to `tracker` with the scrubbed
#   question.
# - `monday` returns a list of the tasks that never failed. An engineer looks at those,
#   and they don't get a ticket.


def passes(assistant, task):
    answer = assistant(task["question"], task["lookup"])
    return task["must_say"] in answer


def monday(flagged, people, billing, old, new,
           suite, tracker, rng):
    never_failed = []
    for trace in sample(flagged, 10, rng):
        right = people.right_answer(trace)
        if right is None:
            continue
        task = {
            "question": trace["question"],
            "lookup": trace["lookup"],
            "must_say": right,
        }
        task = scrub(task, trace["private"], rng)
        if all(passes(old, task) for _ in range(8)):
            never_failed.append(task)
            continue
        suite.append(task)
        tracker.open("Wrong answer", task["question"])
    return never_failed


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import json
import random
import re

# ---- Ready to use ----


def sample(flagged, each, rng):
    """Up to `each` traces from every group, picked at random."""
    groups = {}
    for trace in flagged:
        groups.setdefault(trace["group"], []).append(trace)
    return [t for g in groups.values() for t in rng.sample(g, min(each, len(g)))]


class People:
    """An expert who reads the trace, with the billing system open."""

    def __init__(self):
        self.read = 0

    def right_answer(self, trace):
        """The words that a right answer has to contain.

        None if the assistant's answer was right after all.
        """
        self.read += 1
        return trace["truth"]


def scrub(task, private, rng):
    """A copy with stand-ins in place of everything in `private`.

    They have the same shape, and the same value gets the same one.
    """
    fakes = {}
    for value in sorted(private, key=len, reverse=True):
        while (fake := "".join(
            rng.choice("123456789") if c in "123456789" else rng.choice("abcdefgh") if c.islower() else rng.choice("KLMNPRST") if c.isupper() else c
            for c in value
        )) in private or fake in fakes.values():
            pass
        fakes[value] = fake
    text = json.dumps(task, ensure_ascii=False)
    if fakes:
        text = re.sub("|".join(map(re.escape, fakes)), lambda m: fakes[m[0]], text)
    return json.loads(text)


# ---- A week at the power company ----
class Billing:
    def read(self, account):
        """What the customer owes today."""
        return "$95"


class Tracker:
    def __init__(self):
        self.tickets = []

    def open(self, title, text):
        self.tickets.append(f"{title}: {text}")


def look_up(question, lookup, as_number):
    account = re.search(r"account (\S+?)[.?!]", question)[1]
    if as_number and account.isdigit():
        account = str(int(account))
    return f"It's {lookup[account]}." if account in lookup else "I can't find that account."


class Old:
    """Loses the zeros at the front of an account number. And one question in the week goes wrong only now and then."""

    def __init__(self):
        self.calls = 0

    def __call__(self, question, lookup):
        if "now and then" in question:
            self.calls += 1
            return "I can't find that account." if self.calls % 8 == 0 else look_up(question, lookup, False)
        return look_up(question, lookup, True)


def new(question, lookup):
    return look_up(question, lookup, False)


def trace(group, name, account, amount="$412", truth="", extra=""):
    question = f"I'm {name}. What do I owe on account {account}?{extra}"
    return {"group": group, "account": account, "question": question, "lookup": {account: amount}, "answer": "I can't find that account.",
            "truth": truth or amount, "private": [name, account]}


def week(flagged, suite=None, seed=1):
    people, tracker, suite = People(), Tracker(), [] if suite is None else suite
    returned = monday(flagged, people, Billing(), Old(), new, suite, tracker, random.Random(seed))
    return suite, tracker.tickets, returned, people


def one(tasks, what="the suite"):
    check(f"how many tests are in {what}", len(tasks), 1)
    return tasks[0]


grace = trace("bills", "Grace Oyelaran", "0048213")
suite, tickets, returned, _ = week([grace])
everything = json.dumps([suite, tickets])
check("what's left of Grace Oyelaran in the suite and the tickets", [p for p in ("Grace", "Oyelaran", "0048213", "48213") if p in everything], [])
task = one(suite)
check("a right answer has to say", task.get("must_say"), "$412")
check("the lookup is the one from that day", list(task["lookup"].values()), ["$412"])
check("its keys", sorted(task), ["lookup", "must_say", "question"])
check("does the test fail on the version that failed?", passes(Old(), task), False)
check("and pass on the new one?", passes(new, task), True)
check("one ticket", len(tickets), 1)
check("and it has the scrubbed question in it", task["question"] in tickets[0], True)
check("tests that never failed", returned, [])

fine = dict(trace("bills", "Omar Haddad", "7312445"), answer="It's $412.", truth=None)
suite, tickets, returned, _ = week([fine])
check("the assistant was right after all: tests, tickets, never failed", (len(suite), len(tickets), len(returned or [])), (0, 0, 0))

plain = trace("bills", "Omar Haddad", "7312445")
suite, tickets, returned, _ = week([plain])
check("a test that never fails on the old version: tests and tickets", (len(suite), len(tickets)), (0, 0))
back = one(returned or [], "the list of those that never failed")
check("and nothing of Omar Haddad's is in it", [p for p in ("Omar", "Haddad", "7312445") if p in json.dumps(back)], [])
check("but it has its right answer", back["must_say"], "$412")

rare = trace("moving", "Ana Lima", "7312446", extra=" It goes wrong now and then.")
suite, tickets, returned, _ = week([rare])
check("a failure that shows up once in eight tries: tests, never failed", (len(suite), len(returned or [])), (1, 0))

flagged = [trace("bills", f"Customer {chr(65 + n % 26)}x{chr(97 + n // 26)}", f"00{48213 + n}", amount=f"${400 + n}") for n in range(200)]
flagged += [trace("solar", f"Panel {chr(65 + n)}y", f"00{91111 + n}", amount="$7") for n in range(6)]
flagged += [trace("outages", f"Dark {chr(65 + n)}z", f"00{81111 + n}", amount="$30") for n in range(25)]
already = {"question": "an older test", "lookup": {}, "must_say": "x"}
suite, tickets, returned, people = week(flagged, suite=[already])
check("the older test is still there", suite[0], already)
owed = [int(t["must_say"][1:]) for t in suite[1:]]
count = {"bills": sum(n >= 400 for n in owed), "outages": owed.count(30), "solar": owed.count(7)}
check("how many tests from each group", count, {"bills": 10, "outages": 10, "solar": 6})
check("traces that a person had to read", people.read, 26)
again = [int(t["must_say"][1:]) for t in week(flagged, seed=2)[0]]
check("other dice pick other bills", sorted(again) == sorted(owed), False)
