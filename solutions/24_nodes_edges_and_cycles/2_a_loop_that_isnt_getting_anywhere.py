# Exercise 24.2: A loop that isn't getting anywhere (about 10 minutes)
#
# `after_review` has the bank's hole in it, and it never notices that a letter is stuck.
# `state["notes"]` has one note for each review so far, the newest last. The answers that
# it may give are `"send"`, `"again"` and `"person"`.
#
# - An approved letter is always sent, even if it's the last draft that's allowed.
# - After `MAX_DRAFTS` drafts without an approval, a person gets it.
# - If the last two notes say the same thing, a person gets it at once. The same words
#   with other capital letters or other spaces are the same thing.
# - Otherwise it goes round again.

MAX_DRAFTS = 5


def tidy(note):
    return " ".join(note.lower().split())


def after_review(state):
    if state["approved"]:
        return "send"
    if state["drafts"] >= MAX_DRAFTS:
        return "person"
    last_two = [tidy(note) for note in state["notes"][-2:]]
    if len(last_two) == 2 and last_two[0] == last_two[1]:
        return "person"
    return "again"


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def ask(approved, *notes, drafts=None):
    return after_review({"approved": approved, "drafts": drafts or len(notes), "notes": list(notes)})


check("refused once", ask(False, "Too long."), "again")
check("refused twice, for two reasons", ask(False, "Too long.", "It names an employee."), "again")
check("approved on the first draft", ask(True, "Good."), "send")
check("approved on the fifth and last draft", ask(True, "a", "b", "c", "d", "Good."), "send")
check("refused five times, for five reasons", ask(False, "a", "b", "c", "d", "e"), "person")
check("refused four times, for four reasons", ask(False, "a", "b", "c", "d"), "again")
check("the same note twice in a row", ask(False, "Say who decided.", "Say who decided."), "person")
check("with other capitals and spaces", ask(False, "Too long.", "Say who  decided. ", "say who\ndecided."), "person")
check("the same note, but not in a row", ask(False, "Too long.", "Too cold.", "Too long."), "again")
check("an old pair, and a new note since", ask(False, "Too long.", "Too long.", "Too cold."), "again")
check("one note contains the other", ask(False, "Too long.", "Too long. And it names an employee."), "again")
check("approved, with the same note twice", ask(True, "Fine.", "Fine."), "send")
state = {"approved": False, "drafts": 2, "notes": ["Too Long.", "too long."]}
after_review(state)
check("the state is as it was, because an edge only reads", state, {"approved": False, "drafts": 2, "notes": ["Too Long.", "too long."]})
