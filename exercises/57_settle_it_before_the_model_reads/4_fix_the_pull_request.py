# Exercise 57.4: Fix the pull request (about 30 minutes)
#
# This is the assistant from "Read this code". It works when the person asking may open
# everything, and that's who tested it.
#
# These are ready to use, below the line:
#
# - `index.search(question, group=..., top=...)` with a `group` only looks at what that
#   group may open, going by last night's copy. Without one it looks at everything. A hit
#   has a `name` and a `rev`.
# - `settle(hits, person, library)` is the one from exercise 57.3, and gives `(read,
#   ask)`.
# - `model.ask(prompt, question, docs)` takes the documents as `{label: text}`, which is
#   what `read` is. It gives a reply with `says`, `quote` and `from`, or `None` if the
#   documents don't answer the question. Give it no documents, and it answers from memory.
# - `checked(reply, docs)` is `True` if there's a quote, it's in the document that it
#   names, and every number in the answer is in the quote.
#
# Return `{"says": ..., "from": ..., "ask": ...}`. `ask` is always the list from `settle`.
# If there's no answer, or it doesn't pass the check, `says` and `from` are `None`. Don't
# call the model when there's nothing to read, and leave the cache out.

CACHE = {}


def answer(question, person, index, library, model):
    if question in CACHE:
        return CACHE[question]
    hits = index.search(question, top=50)
    mine = [h for h in hits if person.group in h.groups]
    newest = {}
    for hit in mine:
        known = newest.get(hit.name)
        if known is None or hit.rev > known.rev:
            newest[hit.name] = hit
    docs = {hit.name: hit.text for hit in newest.values()}
    prompt = "Answer the question from these documents."
    # gives what it says, its quote and the document's name
    reply = model.ask(prompt, question, docs)
    CACHE[question] = reply
    return reply


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import re
from collections import namedtuple

Person = namedtuple("Person", "name group")
Hit = namedtuple("Hit", "name rev groups text")


def settle(hits, person, library):
    """What the model may read, as {label: text}, and which owners to ask."""
    read, ask = {}, []
    for name, found in hits:
        rev = library.in_force(name)
        if rev is None:
            continue
        if library.may_open(person, name, rev):
            read[f"{name} rev {rev}"] = library.text(name, rev)
        elif library.may_open(person, name, found):
            if library.owner(name) not in ask:
                ask.append(library.owner(name))
    return read, ask


def checked(reply, docs):
    """Is the quote real, and is every number in the answer in the quote?"""
    def numbers(text):
        return set(re.findall(r"\d+", text))
    return reply["quote"] != "" and reply["quote"] in docs.get(reply["from"], "") and numbers(reply["says"]) <= numbers(reply["quote"])


# ---- A small railway ----
ALL, STAFF = {"staff", "contractor"}, {"staff"}
CLAMPS6, CLAMPS7 = "Set the rail clamps to 180 Nm.", "Set the rail clamps to 240 Nm."
LAMPS2, LAMPS3 = "Replace signal lamps after 900 days.", "Replace signal lamps after 700 days."


class Library:
    """The system that the documents live in. It's always up to date."""

    def __init__(self):
        self.texts = {("T-114", 6): (ALL, CLAMPS6), ("T-114", 7): (STAFF, CLAMPS7), ("T-201", 3): (ALL, "Leave the track 10 minutes before a train."), ("S-20", 2): (ALL, LAMPS2), ("S-20", 3): (ALL, LAMPS3)}
        self.texts |= {(f"N-{i}", 1): (STAFF, f"Notes on ladders, ladders and ladders, part {i}.") for i in range(60)}
        self.texts["L-7", 1] = (ALL, "Check ladders every 30 days.")
        self.gone = set()  # people whose access has ended

    def in_force(self, name):
        return max((rev for n, rev in self.texts if n == name), default=None)

    def may_open(self, person, name, rev):
        return person.name not in self.gone and person.group in self.texts[name, rev][0]

    def text(self, name, rev):
        return self.texts[name, rev][1]

    def owner(self, name):
        return {"T": "Track Standards", "S": "Signals", "N": "Stores", "L": "Stores"}[name[0]]


class Index:
    """Last night's copy. It hasn't heard about revision 3 of S-20 yet."""

    def __init__(self, library):
        self.hits = [Hit(n, rev, groups, text) for (n, rev), (groups, text) in library.texts.items() if (n, rev) != ("S-20", 3)]

    def search(self, question, group=None, top=10):
        words = re.findall(r"\w{4,}", question.lower())
        hits = [h for h in self.hits if group is None or group in h.groups]
        scored = [(sum(h.text.lower().count(w) for w in words), h) for h in hits]
        return [h for score, h in sorted(scored, key=lambda s: -s[0]) if score][:top]


class Model:
    """A stand-in. It quotes the first document that has a word of the question in it."""

    def __init__(self):
        self.read, self.calls, self.adds = [], 0, ""

    def ask(self, prompt, question, docs):
        self.calls += 1
        self.read += docs.values()
        if not docs:
            return {"says": "It's usually about 150 Nm.", "quote": "150 Nm", "from": "memory"}
        for word in re.findall(r"\w{4,}", question.lower()):
            for label, text in docs.items():
                if word in text.lower():
                    return {"says": text + self.adds, "quote": text, "from": label}


library = Library()
index, model = Index(library), Model()
engineer, contractor = Person("Track engineer", "staff"), Person("Contractor", "contractor")


def ask(question, person):
    got = answer(question, person, index, library, model)
    return got if got is None or isinstance(got, dict) and set(got) != {"says", "from", "ask"} else (got["says"], got["from"], got["ask"])


CLAMPS = "How tight are the clamps?"
check("an engineer asks about clamps", ask(CLAMPS, engineer), (CLAMPS7, "T-114 rev 7", []))
check("a contractor asks the same thing", ask(CLAMPS, contractor), (None, None, ["Track Standards"]))
check("the model never saw the old revision", CLAMPS6 in model.read, False)
check("the engineer asks again", ask(CLAMPS, engineer), (CLAMPS7, "T-114 rev 7", []))
check("60 staff notes match better than the one that a contractor may open", ask("Which ladders are safe?", contractor), ("Check ladders every 30 days.", "L-7 rev 1", []))
check("the index is a day behind", ask("When do signal lamps get replaced?", engineer), (LAMPS3, "S-20 rev 3", []))
both = ask("When do I leave the track, and how tight are the clamps?", contractor)
check("one answer, and one owner to ask", both, ("Leave the track 10 minutes before a train.", "T-201 rev 3", ["Track Standards"]))
before = model.calls
check("nothing matches", ask("What's for lunch?", engineer), (None, None, []))
check("so the model wasn't called", model.calls, before)
model.adds = " Check them again after 14 days."
check("the model adds a number of its own", ask(CLAMPS, engineer), (None, None, []))
check("and the owner is still named", ask("When do I leave the track, and how tight are the clamps?", contractor), (None, None, ["Track Standards"]))
model.adds = ""
library.gone.add("Contractor")
check("the contractor's access ends at noon", ask("When do I leave the track?", contractor), (None, None, []))
check("a colleague of theirs still gets an answer", ask("When do I leave the track?", Person("Another contractor", "contractor")), ("Leave the track 10 minutes before a train.", "T-201 rev 3", []))
