# Exercise 26.2: The list that's always missing (about 10 minutes)
#
# An agent checks a new supplier against four lists, one after another, and then writes a
# verdict. Every time a server restarts, one of the four is missing from the file, and
# there's never an error.
#
# Find out why, and fix `run`. After a crash at any moment, all five results have to be
# there, at most one step may have been done twice, and a run that's finished must not do
# anything when it's called again.
#
# `latest(thread)` gives you `(state, node)`, or `None` for a new thread. `put(thread,
# state, node)` saves them. Both are below the line, and so is `nodes`.

AFTER = {
    "sanctions": "owners",
    "owners": "courts",
    "courts": "press",
    "press": "verdict",
    "verdict": "end",
}


def run(thread):
    state, node = latest(thread) or ({}, "sanctions")
    while node != "end":
        put(thread, state, AFTER[node])
        state = {**state, **nodes[node](state)}
        node = AFTER[node]
    return state


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import json


class Died(BaseException):
    """The server is gone."""


saved, done, dies_in = {}, [], []


def put(thread, state, node):
    saved[thread] = json.dumps([state, node])


def latest(thread):
    return tuple(json.loads(saved[thread])) if thread in saved else None


def step(name):
    def node(state):
        done.append(name)
        if dies_in and dies_in[0] == name:  # the work is done, and then the server dies
            dies_in.pop(0)
            raise Died
        return {name: "checked"}
    return node


nodes = {name: step(name) for name in AFTER}


def night(*crashes):
    """One supplier. The server dies once in each of these steps, and another one carries on."""
    saved.clear(), done.clear()
    dies_in[:] = crashes
    for _ in range(len(crashes) + 1):
        try:
            return run("supplier-7")
        except Died:
            pass


everything = dict.fromkeys(AFTER, "checked")
check("a quiet night", night(), everything)
for name in AFTER:
    check(f"the server dies in {name}", night(name), everything)
    check("steps done", len(done), 6)
check("it dies twice in the same step", night("courts", "courts"), everything)
check("steps done", len(done), 7)
check("it dies in the first step and in the last", night("sanctions", "verdict"), everything)
check("steps done", len(done), 7)
check("called again when it's finished", (run("supplier-7"), len(done)), (everything, 7))
run("supplier-8")
check("another supplier starts from the beginning", len(done), 12)
