# Exercise 57.3: Settle what the model may read (about 20 minutes)
#
# The search has run, and it only looked at documents that this person may open. But it
# went by a copy of the permissions, and it can't tell which revision is in force. Write
# `settle`, which decides both before the model reads a word.
#
# `hits` is a list of `(name, rev)`, the best one first. These three ask the library
# itself, so they're never out of date:
#
# - `library.in_force(name)` gives the revision that's in force, or `None` if the
#   document has been withdrawn.
# - `library.may_open(person, name, rev)` is `True` or `False`.
# - `library.text(name, rev)` and `library.owner(name)` give you the words, and the team
#   to ask.
#
# Return `(read, ask)`. `read` is what the model gets: the text of each document, under a
# label like `"T-114 rev 7"`, in the order of the hits. `ask` is a list of owners, each of
# them once. For each hit:
#
# - It's always the revision in force that counts, whichever one the search found.
# - If this person may open the one in force, it goes in `read`.
# - If they may not, but they may still open the one that was found, add its owner to
#   `ask`.
# - If they may open neither, or the document has been withdrawn, leave it out and don't
#   say anything about it.


def settle(hits, person, library):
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


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


class Library:
    current = {"T-114": 7, "T-201": 3, "T-305": 2, "T-306": 4, "M-9": 1, "T-90": None}
    owners = {"T-114": "Track Standards", "T-305": "Signals", "T-306": "Signals", "T-201": "Safety", "M-9": "Legal", "T-90": "Safety"}
    staff_only = {("T-114", 7), ("T-305", 2), ("T-306", 4), ("M-9", 1)}

    def in_force(self, name):
        return self.current[name]

    def may_open(self, person, name, rev):
        return person == "staff" or (person == "contractor" and (name, rev) not in self.staff_only)

    def text(self, name, rev):
        return f"what {name} says in rev {rev}"

    def owner(self, name):
        return self.owners[name]


lib = Library()
new = {"T-114 rev 7": "what T-114 says in rev 7"}
safety = {"T-201 rev 3": "what T-201 says in rev 3"}
check("staff find the newest one", settle([("T-114", 7)], "staff", lib), (new, []))
check("staff find an old one, and get the one in force", settle([("T-114", 6)], "staff", lib), (new, []))
check("both revisions are found, and one is read", settle([("T-114", 6), ("T-114", 7)], "staff", lib), (new, []))
check("a contractor finds the old one", settle([("T-114", 6)], "contractor", lib), ({}, ["Track Standards"]))
check("and an older one still", settle([("T-114", 5), ("T-114", 6)], "contractor", lib), ({}, ["Track Standards"]))
check("one to read, and one to ask about", settle([("T-114", 6), ("T-201", 3)], "contractor", lib), (safety, ["Track Standards"]))
check("two documents with one owner, and another", settle([("T-306", 3), ("T-114", 6), ("T-305", 1)], "contractor", lib), ({}, ["Signals", "Track Standards"]))
check("the copy was out of date: they may open neither", settle([("M-9", 1), ("T-201", 3)], "contractor", lib), (safety, []))
check("their access ended at noon", settle([("T-114", 6), ("T-201", 3)], "left the company", lib), ({}, []))
check("a document that's been withdrawn", settle([("T-90", 5)], "staff", lib), ({}, []))
read, ask = settle([("T-201", 2), ("T-306", 4), ("T-114", 7)], "staff", lib)
check("the order of the hits is kept", list(read), ["T-201 rev 3", "T-306 rev 4", "T-114 rev 7"])
check("nothing was found", settle([], "staff", lib), ({}, []))
