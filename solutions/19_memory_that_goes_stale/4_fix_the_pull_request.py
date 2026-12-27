# Exercise 19.4: Fix the pull request (about 30 minutes)
#
# This is the memory from "Read this code". It has passed its tests. The checks below are
# what happens in the months after.
#
# `supported(found, turns)` is ready to use, below the line. It's `True` if the quote is
# in something the customer said and the value is in the quote. `SUBJECTS` is there too:
# the subjects that may be noted. The plan isn't one of them. (You'd save the quote with
# each note as well. It's left out here to keep the code short.)
#
# `db` has four things: `db.notes` and `db.calls` are lists, `db.billing` gives you a
# customer's plan today, as in `db.billing[4417]`, and `db.forgotten` is an empty dict for
# you to use.
#
# What it should do:
#
# - `before_call` returns the newest value for each subject, by the day of the call that
#   it came from, if that's at most 30 days ago. It adds `"plan"`, from billing. It
#   changes nothing.
# - `every_night` reads each call once. It only saves notes that are supported, on a
#   subject in `SUBJECTS`, under the customer whose call it was.
# - `forget` gets one more thing to do. After it, nothing that this customer said up to
#   and including `today` may be in `db.notes` or `db.calls`, or come back. If a call from
#   before arrives late, the next `every_night` throws it out unread. What they say on a
#   later day is noted as usual.

from datetime import date, timedelta

MAX_AGE = timedelta(days=30)


def before_call(db, customer, today):
    """What the assistant is told about this customer."""
    facts = {}
    for note in sorted(db.notes, key=lambda n: n["day"]):
        if note["customer"] != customer:
            continue
        if today - note["day"] > MAX_AGE:
            continue
        facts[note["about"]] = note["value"]
    facts["plan"] = db.billing[customer]
    return facts


def every_night(db, model):
    """Reads the new calls, and takes notes."""
    db.calls = [
        call for call in db.calls if call["day"]
        > db.forgotten.get(call["customer"], date.min)]
    for call in db.calls:
        if call["read"]:
            continue
        customer, turns = call["customer"], call["turns"]
        for found in model.take_notes(turns):
            if found["about"] not in SUBJECTS:
                continue
            if not supported(found, turns):
                continue
            db.notes.append({
                "customer": customer,
                "about": found["about"],
                "value": found["value"],
                "day": call["day"],
            })
        call["read"] = True


def forget(db, customer, today):
    db.notes = [note for note in db.notes
                if note["customer"] != customer]
    db.calls = [call for call in db.calls
                if call["customer"] != customer]
    db.forgotten[customer] = today


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import copy
import re

# ---- Ready to use ----
SUBJECTS = {"language", "modem", "visits"}


def supported(found, turns):
    """Did the customer say it, and is the value in the quote?"""
    def tidy(words):
        return f" {' '.join(re.findall(r'\w+', words.lower()))} "
    value, quote = tidy(found["value"]), tidy(found["quote"])
    said = any(who == "customer" and quote in tidy(words)
               for who, words in turns)
    return bool(value.strip()) and value in quote and said


# ---- The months after ----
class Database:
    def __init__(self, **billing):
        self.notes, self.calls, self.forgotten = [], [], {}
        self.billing = {4417: "Pro", 9020: "Basic"}

    def call(self, customer, day, *turns):
        self.calls.append({"customer": customer, "day": day, "turns": list(turns), "read": False})


class Model:
    """A stand-in. It proposes a note for every value that it hears, whoever says it, and it can get the customer wrong."""

    heard = {"Basic": "plan", "Pro": "plan", "basement": "modem", "hall": "modem", "Arabic": "language", "English": "language", "after five": "visits"}

    def __init__(self):
        self.reads, self.customer = 0, 4417

    def take_notes(self, turns):
        self.reads += 1
        return [{"customer": self.customer, "about": about, "value": value, "quote": words} for _, words in turns for value, about in self.heard.items() if value in words]


def rest(facts):
    """Everything but the plan."""
    return {about: value for about, value in facts.items() if about != "plan"}


march, week = date(2026, 3, 2), timedelta(days=7)

db, model = Database(), Model()
db.call(4417, march, ("customer", "The modem is in the basement."))
every_night(db, model)
check("a quiet day", rest(before_call(db, 4417, march + week)), {"modem": "basement"})
check("30 days later it's still used", rest(before_call(db, 4417, march + timedelta(days=30))), {"modem": "basement"})
check("and it isn't after 31, though it was used in between", rest(before_call(db, 4417, march + timedelta(days=31))), {})

before = copy.deepcopy(db.notes)
before_call(db, 4417, march + week)
check("reading a note doesn't change it", db.notes, before)

db, model = Database(), Model()
db.call(4417, march, ("customer", "The modem is in the basement."))
db.call(4417, march + week, ("customer", "The modem is in the hall now."))
every_night(db, model)
check("they moved: the modem is in the", rest(before_call(db, 4417, march + week * 2)), {"modem": "hall"})
db.call(4417, march + timedelta(days=3), ("customer", "It's in the basement."))  # it arrived late
every_night(db, model)
check("a call from before that arrives late: it's still in the", rest(before_call(db, 4417, march + week * 2)), {"modem": "hall"})

db, model = Database(), Model()
db.call(4417, march, ("customer", "The modem is in the basement."))
every_night(db, model)
for n in range(1, 9):
    day = march + week * n
    where = before_call(db, 4417, day).get("modem")
    if where:
        db.call(4417, day, ("customer", "It's slow again."), ("assistant", f"I see that the modem is in the {where}."))
        every_night(db, model)
check("eight weekly calls, and only the assistant says basement: is it still noted?", where, None)

db, model = Database(), Model()
db.call(4417, march, ("customer", "I'm on Basic."), ("assistant", "You're on Basic."))
every_night(db, model)
check("the plan is billing's, whatever was said", before_call(db, 4417, march + week).get("plan"), "Pro")
db.billing[4417] = "Business"
check("and it's today's", before_call(db, 4417, march + week).get("plan"), "Business")
check("so there's no note about it", [n for n in db.notes if n["about"] == "plan"], [])

db, model = Database(), Model()
db.call(9020, march, ("customer", "Please write in Arabic."))
every_night(db, model)
check("the model names the wrong customer: 4417 is told", rest(before_call(db, 4417, march + week)), {})
check("and 9020 is told", rest(before_call(db, 9020, march + week)), {"language": "Arabic"})
every_night(db, model)
check("each call is read once", model.reads, 1)

db, model = Database(), Model()
db.call(4417, march, ("customer", "The modem is in the basement."))
db.call(9020, march, ("customer", "Only after five."))
model.customer = 9020
every_night(db, model)
db.call(4417, march + week, ("customer", "Please write in Arabic."))  # not read yet
forget(db, 4417, march + week)
check("forget 4417: what's left in the notes", [n["customer"] for n in db.notes], [9020])
check("and in the calls", [c["customer"] for c in db.calls], [9020])
every_night(db, model)
check("the next night", rest(before_call(db, 4417, march + week * 2)), {})
db.call(4417, march + week, ("customer", "Please write in Arabic."))  # it arrives late
every_night(db, model)
check("a call from that same day arrives late", rest(before_call(db, 4417, march + week * 2)), {})
check("and their words aren't kept in it", [c["turns"] for c in db.calls if c["customer"] == 4417 and c["turns"]], [])
db.call(4417, march + week * 2, ("customer", "English, please."))
every_night(db, model)
check("they ring again a week later, and that's noted", rest(before_call(db, 4417, march + week * 3)), {"language": "English"})
check("the other customer never noticed", rest(before_call(db, 9020, march + week)), {"visits": "after five"})
