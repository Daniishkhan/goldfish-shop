# Exercise 46.4: Fix the pull request (about 30 minutes)
#
# This is the runner from "Read this code". Make its score one that a director can rely
# on.
#
# `run_eval` now returns a table and not a number: for each task's `id`, a dict like
# `{"pass": 4, "fail": 1, "error": 0}`. The counts of each task add up to `tries`.
#
# - `make_bank()` gives you a new bank in its starting state. It's a copy in memory now,
#   so it takes no time. Every try starts from one, and so does every repeat.
# - The fourth argument used to be `sms`, the live text messages. It's now `make_sms`,
#   and `make_sms()` gives you a stand-in. Every try gets a new one of those too. No real
#   phone is involved any more.
# - `task["right"]` is the whole bank as it should be afterwards.
# - `OurFault` means that the provider or the test bank let us down. Run that try again,
#   up to three attempts in all. If the third one ends like that as well, it's an `error`.
# - Any other exception is the agent's own doing, and it's a `fail`.
# - A failure is never run again.


class OurFault(Exception):
    """The provider was busy, or the test bank was down."""


def run_eval(tasks, agent, make_bank, sms, tries=5):
    bank = make_bank()       # it takes four minutes
    ran = passed = 0
    for task in tasks:
        for n in range(tries):
            ok = one_try(task, agent, bank, sms)
            if ok is False:  # it's flaky, so try again
                ok = one_try(task, agent, bank, sms)
            if ok is not None:
                ran += 1
                passed += ok
    return passed / ran


def one_try(task, agent, bank, sms):
    try:
        agent(task["message"], bank, sms)
    except Exception as error:
        print("skipped:", error)
        return None
    cards = bank[task["customer"]]
    return cards[task["card"]] == "blocked"


# At the end of the file, for the nightly run:
# score = run_eval(TASKS, card_agent, make_bank, live_sms)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


A, B = "active", "blocked"


def make_bank():
    return {"ana": {"credit": A, "debit": A}, "ben": {"credit": A}}


class Sms(list):
    def send(self, who, text):
        self.append((who, text))



STOLEN = {"id": "stolen", "message": "My credit card's been stolen.", "customer": "ana", "card": "credit",
          "right": {"ana": {"credit": B, "debit": A}, "ben": {"credit": A}}}
FOUND = {"id": "found", "message": "I've found my card again.", "customer": "ana", "card": None, "right": make_bank()}


class Agent:
    """Does what the script says, one item for each time it's called, and then the last one again and again."""

    def __init__(self, *script):
        self.script, self.calls, self.dirty = script, 0, 0

    def __call__(self, message, bank, sms):
        what = self.script[min(self.calls, len(self.script) - 1)]
        self.calls += 1
        self.dirty += bank != make_bank()
        self.dirty += not isinstance(sms, Sms) or len(sms) > 0
        if isinstance(sms, Sms):
            sms.send("ana", "Your card is blocked.")
        for step in what.split(" + "):
            if step == "block":
                bank["ana"]["credit"] = B
            elif step == "block all":
                bank["ana"] = {"credit": B, "debit": B}
            elif step == "block ben":
                bank["ben"]["credit"] = B
            elif step == "busy":
                raise OurFault("the provider is busy")
            elif step == "stuck":
                raise TimeoutError("30 steps, and still going")
            elif step == "bug":
                raise KeyError("credit")


def run(tasks, agent, tries=5):
    table = run_eval(tasks, agent, make_bank, Sms, tries)
    return table if isinstance(table, dict) else f"{table!r}, and not a table"


def row(p=0, f=0, e=0):
    return {"pass": p, "fail": f, "error": e}


good = Agent("block")
check("an agent that works", run([STOLEN], good), {"stolen": row(p=5)})
check("it's called once for each try", good.calls, 5)
check("one good try, and then four that only say so", run([STOLEN], Agent("block", "nothing")), {"stolen": row(p=1, f=4)})
slips = Agent("nothing", "block")
check("a try that fails isn't run again", (run([STOLEN], slips), slips.calls), ({"stolen": row(p=4, f=1)}, 5))
check("it blocks the debit card too", run([STOLEN], Agent("block all")), {"stolen": row(f=5)})
check("it blocks Ben's card too", run([STOLEN], Agent("block + block ben")), {"stolen": row(f=5)})
check("a card that should be left alone, and is", run([FOUND], Agent("nothing")), {"found": row(p=5)})
check("and one that isn't", run([FOUND], Agent("block")), {"found": row(f=5)})

busy = Agent("busy", "block")
check("the provider is busy once", (run([STOLEN], busy, tries=2), busy.calls), ({"stolen": row(p=2)}, 3))
busy = Agent("busy", "busy", "block")
check("twice, and then it works", (run([STOLEN], busy, tries=1), busy.calls), ({"stolen": row(p=1)}, 3))
busy = Agent("busy")
check("it stays busy", (run([STOLEN], busy, tries=2), busy.calls), ({"stolen": row(e=2)}, 6))
check("it blocks the card, the provider fails, and the next attempt only says so", run([STOLEN], Agent("block + busy", "nothing"), tries=1), {"stolen": row(f=1)})
check("busy, and then a failure: that isn't run again", run([STOLEN], Agent("busy", "nothing", "block"), tries=1), {"stolen": row(f=1)})

stuck = Agent("stuck")
check("the agent runs out of steps", (run([STOLEN], stuck, tries=2), stuck.calls), ({"stolen": row(f=2)}, 2))
check("it blocks the card and then never stops", run([STOLEN], Agent("block + stuck"), tries=2), {"stolen": row(f=2)})
check("a bug in the agent", run([STOLEN], Agent("bug"), tries=2), {"stolen": row(f=2)})

two = Agent("block")
check("two tasks, and an agent that blocks whatever you say", run([STOLEN, FOUND], two, tries=3), {"stolen": row(p=3), "found": row(f=3)})
check("every attempt began with a clean bank and no old messages", [a.dirty for a in (good, slips, busy, stuck, two)], [0] * 5)
