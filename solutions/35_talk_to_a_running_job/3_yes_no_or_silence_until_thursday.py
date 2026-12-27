# Exercise 35.3: Yes, no, or silence until Thursday (about 20 minutes)
#
# Write the three functions behind an approval that a person may never answer. `history`
# is a list of rows, and each row is `(name, value)`. Three kinds of row can decide a
# case: `("approve", who)`, `("refuse", who)` and `("deadline", None)`. The first of them
# in the list counts, and the later ones don't. The list has other rows in it as well.
#
# - `outcome(history)` returns the row that decided, or `None` if none has.
# - `answer(history, name, who)` is an update. If the case is undecided, it adds `(name,
#   who)`. If it's decided, it adds nothing. Either way it returns the row that decided,
#   so that the person hears what counts.
# - `time_is_up(history)` is called when the timer goes off. It adds the deadline,
#   unless the case is decided. It returns the row that decided.


def outcome(history):
    for name, value in history:
        if name in ("approve", "refuse", "deadline"):
            return (name, value)
    return None


def answer(history, name, who):
    if outcome(history) is None:
        history.append((name, who))
    return outcome(history)


def time_is_up(history):
    return answer(history, "deadline", None)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


start = [("add_fees", 28), ("reminder", "Ines")]

history = list(start)
check("an open case has no outcome", outcome(history), None)
check("and asking adds no row", history, start)
check("Ines approves, and hears", answer(history, "approve", "Ines"), ("approve", "Ines"))
check("Omar refuses a minute later, and hears", answer(history, "refuse", "Omar"), ("approve", "Ines"))
check("Ines clicks twice, and hears", answer(history, "approve", "Ines"), ("approve", "Ines"))
check("then the timer goes off", time_is_up(history), ("approve", "Ines"))
check("the history has one answer in it", history, [*start, ("approve", "Ines")])

history = list(start)
check("Omar refuses first", answer(history, "refuse", "Omar"), ("refuse", "Omar"))
check("so Ines can't approve", answer(history, "approve", "Ines"), ("refuse", "Omar"))
check("and that history has", history, [*start, ("refuse", "Omar")])

history = list(start)
check("silence until Thursday", time_is_up(history), ("deadline", None))
check("a yes on Friday", answer(history, "approve", "Ines"), ("deadline", None))
check("the timer goes off twice", time_is_up(history), ("deadline", None))
check("and the history has", history, [*start, ("deadline", None)])

old = [("reminder", "Omar"), ("refuse", "Omar"), ("add_fees", 1), ("approve", "Ines"), ("deadline", None)]
check("an old history where three rows want to decide", outcome(old), ("refuse", "Omar"))
check("an empty history", outcome([]), None)
