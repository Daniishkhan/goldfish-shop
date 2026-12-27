# Exercise 23.4: Fix the pull request (about 30 minutes)
#
# This is the record from "Read this code". The checks below run its readers in every
# order, run some of them twice, and give all of them the state from before any had
# finished, as a queue would.
#
# Give the state this shape, so that a repeat lands in the same place:
#
# - `findings`: for each source that has answered, what `model.read` gave as `findings`
# - `debt`: for each source that has answered, its number, or `None` if it didn't say
# - `cents`: for each call's `id`, what it cost
# - `failed`: for each source that failed, the error as text
#
# `read` returns only an update, and changes nothing. `ready` is true when every source in
# `SOURCES` has answered, and only then: a failed one hasn't. `debt` returns the number
# from the most trusted source that has one, or `None`. `finished` isn't needed any more.

# the most trusted source first
SOURCES = ["accounts", "contracts", "court",
           "owners", "news"]


def new_review(company):
    return {"company": company, "findings": [],
            "debt": None, "cents": 0, "finished": 0}


def read(state, source, documents, model):
    """One reader. It returns what it has changed."""
    try:
        answer = model.read(source, documents)
    except Exception as error:
        print("failed:", source, error)
        return {"finished": 1}
    findings = state["findings"]
    findings += answer["findings"]
    update = {"findings": findings, "finished": 1,
              "cents": answer["cents"]}
    if answer["debt"]:
        update["debt"] = answer["debt"]
    return update


def apply(state, update):
    new = dict(state)
    for field, value in update.items():
        if field in ("cents", "finished"):
            new[field] = state[field] + value
        else:
            new[field] = value
    return new


def ready(state):
    """May the summary be written?"""
    return state["finished"] >= len(SOURCES)


def debt(state):
    """The number at the top of the summary."""
    return state["debt"]


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import copy
from itertools import permutations


class Model:
    """Gives each source its answer, and a new ID for each call."""

    def __init__(self, debts, down=()):
        self.debts, self.down, self.calls = debts, set(down), 0

    def read(self, source, documents):
        self.calls += 1
        if source in self.down:
            raise ConnectionError("the provider is down")
        found = [] if source == "owners" else [f"{source}: something"]
        return {"id": f"call-{self.calls}", "findings": found, "debt": self.debts.get(source), "cents": 9}


def tried(work):
    """What it gives, or the error that it ends in."""
    try:
        return work()
    except Exception as error:
        return f"{type(error).__name__}: {error}"


def run(state, sources, model):
    """All of them start from the same state, and their updates come in one after another."""
    updates = [read(copy.deepcopy(state), s, ["page 1"], model) for s in sources]
    for update in updates:
        state = apply(state, update)
    return state


BANK = {"accounts": 41, "contracts": 44, "news": 14}
ALL = {s: [] if s == "owners" else [f"{s}: something"] for s in SOURCES}

state = tried(lambda: run(new_review(4471), SOURCES, Model(BANK)))
check("a quiet night: it's ready", tried(lambda: ready(state)), True)
check("the findings", tried(lambda: state["findings"]), ALL)
check("the debt", tried(lambda: debt(state)), 41)
check("the cost of each call", tried(lambda: state["cents"]), {f"call-{n}": 9 for n in range(1, 6)})
check("the company is still", tried(lambda: state["company"]), 4471)

ends = [tried(lambda: (lambda s: (s["findings"] == ALL, ready(s), debt(s)))(run(new_review(4471), order, Model(BANK)))) for order in permutations(SOURCES)]
check("orders that end in something else, out of 120", sum(end != (True, True, 41) for end in ends), 0)

before = tried(lambda: run(new_review(4471), ["accounts"], Model(BANK)))
kept = copy.deepcopy(before)
update = tried(lambda: read(before, "court", ["page 1"], Model(BANK)))
check("reading changes nothing: the state is as it was", before == kept, True)
sent = copy.deepcopy(update)
after = tried(lambda: apply(before, update))
check("joining changes nothing: the old state is as it was", before == kept, True)
check("and so is the update", update == sent, True)
check("but the new state has both", tried(lambda: sorted(after["findings"])), ["accounts", "court"])

waiting = []
for slow in SOURCES:
    others = [s for s in SOURCES if s != slow]
    for twice in others:
        state = tried(lambda: run(new_review(4471), [*others, twice], Model(BANK)))
        if tried(lambda: ready(state)) is not False:
            waiting.append(slow)
check("one ran twice, one is still reading: summaries that go out too early", len(waiting), 0)

model = Model(BANK)
state = tried(lambda: run(new_review(4471), [*SOURCES, "news"], model))
check("the news ran twice: its findings are there once", tried(lambda: state["findings"]), ALL)
check("and both calls were paid for", tried(lambda: sum(state["cents"].values())), 54)
one = tried(lambda: read(new_review(4471), "news", ["page 1"], Model(BANK)))
state = tried(lambda: apply(apply(new_review(4471), one), one))
check("one update arrives twice: it was paid for once", tried(lambda: sum(state["cents"].values())), 9)

state = tried(lambda: run(new_review(4471), SOURCES, Model(BANK, down=["court"])))
check("the court reader failed: it isn't ready", tried(lambda: ready(state)), False)
check("and the state says why", tried(lambda: state["failed"]), {"court": "the provider is down"})
state = tried(lambda: run(state, ["court"], Model(BANK)))
check("the court was read after all: now it's ready", tried(lambda: ready(state)), True)

state = tried(lambda: run(new_review(4471), SOURCES, Model({"accounts": 0, "news": 14})))
check("the accounts say that it owes nothing", tried(lambda: debt(state)), 0)
state = tried(lambda: run(new_review(4471), SOURCES, Model({"news": 14, "court": 30})))
check("only the court and the news have a number", tried(lambda: debt(state)), 30)
state = tried(lambda: run(new_review(4471), SOURCES, Model({})))
check("no source has one", tried(lambda: debt(state)), None)
check("nothing has been read yet", tried(lambda: (ready(new_review(1)), debt(new_review(1)))), (False, None))
