# Exercise 13.2: The exit that's never reached (about 15 minutes)
#
# This detector should end a run after 8 steps in a row that brought no news. It has never
# ended one. Last week an agent asked for the same missing file 40 times, and another
# tried 40 different names for it.
#
# Repair `step`. It returns `True` when the run should stop. A step is news if both of
# these are true:
#
# - `result.error` is `False`: the tool could do what it was asked
# - in this run, that same tool hasn't given that same text for that same input before
#
# `call.id` is made by the provider, and it's different for every call.


class Watch:
    def __init__(self):
        self.seen = set()
        self.quiet = 0  # steps in a row without news

    def step(self, call, result) -> bool:
        this = (call.name, call.input, result.text)
        news = not result.error and this not in self.seen
        self.seen.add(this)
        self.quiet = 0 if news else self.quiet + 1
        return self.quiet >= 8


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


from collections import namedtuple

Call, Result = namedtuple("Call", "name input id"), namedtuple("Result", "text error")


def watch(steps):
    """The step at which it stops the run, or None."""
    w = Watch()
    for n, (name, given, text, error) in enumerate(steps, 1):
        if w.step(Call(name, given, f"call_{n}"), Result(text, error)):
            return n
    return None


log = [("read_log", f"page {n}", f"page {n} says something", False) for n in range(40)]
missing = ("read_config", "premium.yaml", "no such file", True)
names = [("read_config", f"place-{n}/premium.yaml", f"no such file: place-{n}/premium.yaml", True) for n in range(40)]
same = ("read_log", "today", "02:14 cannot start", False)

check("40 pages of a log: it's never stopped", watch(log), None)
check("the same missing file, again and again: stopped at step", watch([missing] * 40), 8)
check("a new name each time, and never a file: stopped at step", watch(names), 8)
check("the same log, again and again: the first time was news, so it's stopped at step", watch([same] * 40), 9)
check("three pages, and then the missing file: stopped at step", watch(log[:3] + [missing] * 40), 11)
check("seven quiet steps, a page, and seven more: it's never stopped", watch([missing] * 7 + log[:1] + [missing] * 7), None)
check("in circles between two files that it has read: stopped at step", watch(log[:2] * 20), 10)
check("the same input for two tools is two different things", watch([(tool, "premium", "ok", False) for tool in "abcdefghij"]), None)
check("the same call, with a new answer each time: it's never stopped", watch([("export_state", "premium", f"{n}% done", False) for n in range(40)]), None)
check("the same answer to a different question is news", watch([("read_config", f"{n}.yaml", "host: db7", False) for n in range(40)]), None)
a, b = Watch(), Watch()
for n in range(7):
    a.step(Call("read_config", "x", f"a{n}"), Result("no such file", True))
check("two runs don't share what they've seen", b.step(Call("read_config", "x", "b0"), Result("no such file", True)), False)
