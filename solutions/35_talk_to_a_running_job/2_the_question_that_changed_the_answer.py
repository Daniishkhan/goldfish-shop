# Exercise 35.2: The question that changed the answer (about 10 minutes)
#
# `page` is a query, so it isn't written in the history. But it writes down who is reading
# the case, and after a deploy that's forgotten. Then a second supervisor is told that the
# case is theirs.
#
# `take` is an update, and updates are in the history. Move the work to where it survives:
#
# - `take(who)` makes `who` the reader if there isn't one yet. It returns the name of
#   whoever has the case.
# - `page(who)` changes nothing. It returns `amount`, `reader`, and `yours`, which is
#   `True` if `who` is the reader.


class Case:
    def __init__(self):
        self.fees = 3
        self.reader = None

    def add_fees(self, count):  # a signal
        self.fees += count

    def take(self, who):  # an update
        if self.reader is None:
            self.reader = who
        return self.reader

    def page(self, who):  # a query
        return {
            "amount": self.fees * 60,
            "reader": self.reader,
            "yours": self.reader == who,
        }


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def rebuild(history):
    case = Case()
    for name, value in history:
        getattr(case, name)(value)
    return case


def page(amount, reader, yours):
    return {"amount": amount, "reader": reader, "yours": yours}


case = Case()
before = dict(vars(case))
check("the case is free, and Omar looks at it", case.page("Omar"), page(180, None, False))
check("looking has changed nothing", dict(vars(case)), before)
check("Ines takes it, and is told who has it", case.take("Ines"), "Ines")
check("Omar tries to take it, and is told", case.take("Omar"), "Ines")
check("Ines takes it a second time", case.take("Ines"), "Ines")
check("Ines looks", case.page("Ines"), page(180, "Ines", True))
check("Omar looks", case.page("Omar"), page(180, "Ines", False))

history = [("take", "Omar"), ("add_fees", 2), ("take", "Ines")]
case = rebuild(history)
check("after a deploy, Omar still has the case", case.page("Omar"), page(300, "Omar", True))
check("and Ines doesn't", case.page("Ines"), page(300, "Omar", False))
