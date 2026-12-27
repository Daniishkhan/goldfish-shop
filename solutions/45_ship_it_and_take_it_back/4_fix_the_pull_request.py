# Exercise 45.4: Fix the pull request (about 30 minutes)
#
# This is the code from "Read this code". It gets a release to a small group and takes it
# back, and the checks below are a bad afternoon.
#
# Two of the chapter's functions are ready to use, below the line. `version_for(customer,
# rollout)` picks a release, the same one every time. `take_back(store, bad, good)` stops
# a release and moves or holds its sleeping runs.
#
# This is what the store can do:
#
# - `store.rollout()` gives you `{"old": "v41", "new": "v42", "share": 10}`, and
#   `store.set_rollout(share=0)` changes it.
# - `store.add_run(customer, shop, number, release=name)` writes the release on the run.
#   Later you find it in `run["release"]`.
# - `store.find_orders(shop=..., number=...)` gives you a list. Two shops can both have
#   an order 1042.
# - `store.stopped()` is the set of releases that were taken back.
# - `store.runs` has every run, and `store.alarms()` whatever is wrong at the moment.
#
# A run finishes on the release that it started with. If that release is stopped while the
# model is thinking, don't pay. Leave the run as `take_back` left it, and it will be woken
# again. A run that's `held` isn't woken: `wake` does nothing with it.
#
# `widen` may only double the share once there are 40 finished runs on the new release.
# Releases are never deleted.

NEEDED = 40  # finished runs on the new release


def start(store, customer, shop, number):
    name = version_for(customer, store.rollout())
    run = store.add_run(customer, shop, number, release=name)
    store.ask_for_photo(run, store.releases[name])
    return run


def wake(store, run, photo):
    if run["state"] != "asleep":
        return
    name = run["release"]
    order = store.find_orders(
        shop=run["shop"], number=run["number"])[0]
    release = store.releases[name]
    answer = store.ask_model(release, run, order, photo)
    if name in store.stopped():
        return  # take_back has moved it, or it's held
    if answer == "refund":
        store.pay(run, order["amount"])
    run["state"], run["answer"] = "done", answer


def go_back(store):
    rollout = store.rollout()
    store.set_rollout(share=0)
    take_back(store, rollout["new"], rollout["old"])


def widen(store):
    """Runs every hour, until everyone has it."""
    share = store.rollout()["share"]
    new = store.rollout()["new"]
    done = [run for run in store.runs
            if run["release"] == new and run["state"] == "done"]
    if not store.alarms() and len(done) >= NEEDED:
        store.set_rollout(share=min(100, share * 2))


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import hashlib

# ---- The chapter's functions ----


def version_for(customer, rollout):
    """The same customer gets the same release, on every server."""
    digest = hashlib.sha256(f"{rollout['new']}:{customer}".encode()).hexdigest()
    new = int(digest, 16) % 100 < rollout["share"]
    return rollout["new"] if new else rollout["old"]


def take_back(store, bad, good):
    """Stops a release, and moves or holds the runs that are asleep on it."""
    store.stop(bad)
    a, b = store.releases[bad], store.releases[good]
    differ = {part for part in set(a) | set(b) if a.get(part) != b.get(part)}
    for run in store.runs:
        if run["release"] == bad and run["state"] == "asleep":
            if differ <= {"prompt"}:
                run["release"], run["was"] = good, bad
            else:
                run["state"] = "held"


# ---- A bad afternoon ----
class Store:
    def __init__(self, share=0, tools=("find_order", "refund")):
        bundle = {"image": "sha256:9f2c", "tools": ("find_order", "refund"), "prompt": "a broken product"}
        self.releases = {"v41": bundle, "v42": {**bundle, "prompt": "a damaged product", "tools": tools}}
        self._rollout = {"old": "v41", "new": "v42", "share": share}
        self._stopped, self.runs, self.paid, self.asked, self.trouble = set(), [], [], [], []
        self.meanwhile = lambda: None
        self.orders = [
            {"shop": "garden", "number": 1042, "amount": 900},
            {"shop": "shoes", "number": 1042, "amount": 60},
            {"shop": "shoes", "number": 1043, "amount": 75},
        ]

    def rollout(self):
        return dict(self._rollout)

    def set_rollout(self, **changes):
        self._rollout.update(changes)

    def stop(self, name):
        self._stopped.add(name)

    def stopped(self):
        return set(self._stopped)

    def alarms(self):
        return list(self.trouble)

    def add_run(self, customer, shop, number, release=None):
        run = {"id": len(self.runs) + 1, "customer": customer, "shop": shop, "number": number, "release": release, "state": "asleep"}
        self.runs.append(run)
        return run

    def ask_for_photo(self, run, release):
        self.asked.append((run["id"], release["prompt"]))

    def find_orders(self, shop=None, number=None):
        return [o for o in self.orders if shop in (None, o["shop"]) and number in (None, o["number"])]

    def ask_model(self, release, run, order, photo):
        """A stand-in. "Damaged" covers a dented box, and "broken" doesn't."""
        self.meanwhile()
        self.answered = release["prompt"]
        covers = {"a broken product": ["cracked screen"], "a damaged product": ["cracked screen", "dented box"]}
        return "refund" if photo in covers[release["prompt"]] else "no refund"

    def pay(self, run, amount):
        self.paid.append((run["id"], amount))


people = [f"customer-{n}" for n in range(300)]

store = Store(share=50)
seen = {person: {start(store, person, "shoes", 1042)["release"] for _ in range(4)} for person in people}
check("customers who got two releases in four visits", sum(len(names) > 1 for names in seen.values()), 0)
check("each run has the name of its release on it", {run["release"] for run in store.runs}, {"v41", "v42"})
wrong_words = [id for id, words in store.asked if words != store.releases.get(store.runs[id - 1]["release"], {}).get("prompt")]
check("runs whose first message came from another release", len(wrong_words), 0)

store = Store(share=100)
run = start(store, "ada", "shoes", 1043)
store.set_rollout(share=0)
wake(store, run, "cracked screen")
check("the share changed while it was asleep: it finishes on", store.answered, "a damaged product")
store = Store(share=0)
run = start(store, "ada", "shoes", 1043)
store.set_rollout(share=100)
wake(store, run, "dented box")
check("and an old run isn't answered by the new release", (store.answered, store.paid), ("a broken product", []))
check("it's done", (run["state"], run.get("answer")), ("done", "no refund"))

store = Store()
first, second = start(store, "ada", "garden", 1042), start(store, "bob", "shoes", 1042)
wake(store, first, "cracked screen")
wake(store, second, "cracked screen")
check("two shops, and both have an order 1042: we paid", store.paid, [(1, 900), (2, 60)])
store = Store()
wake(store, start(store, "bob", "shoes", 1042), "cracked screen")
check("the shoe shop's customer comes first: we paid", store.paid, [(1, 60)])

store = Store(share=100)
asleep = [start(store, person, "shoes", 1042) for person in people[:20]]
wake(store, asleep[0], "dented box")
go_back(store)
check("after going back, the share is", store.rollout()["share"], 0)
check("the releases are all still there", sorted(store.releases), ["v41", "v42"])
for run in asleep[1:]:
    wake(store, run, "dented box")
check("20 runs slept through it, and one had been paid: refunds for dented boxes", len(store.paid), 1)
check("the others are finished", {run["state"] for run in asleep}, {"done"})
check("the paid one still says who did it", asleep[0]["release"], "v42")

store = Store(share=100, tools=("find_order", "refund", "find_photos"))
run = start(store, "ada", "shoes", 1042)
go_back(store)
wake(store, run, "cracked screen")
check("a tool changed too, so the run is held, and nothing is paid", (run["state"], store.paid), ("held", []))

store = Store()
run = start(store, "ada", "shoes", 1042)
run["state"] = "held"  # by a person, for a reason of their own
wake(store, run, "cracked screen")
check("a run that a person is holding: it's still, and we paid", (run["state"], store.paid), ("held", []))

for tools, state in ((("find_order", "refund"), "asleep"), (("refund",), "held")):
    store = Store(share=100, tools=tools)
    run = start(store, "ada", "shoes", 1042)
    store.meanwhile = lambda: go_back(store) if not store.stopped() else None
    wake(store, run, "dented box")
    check(f"we go back while the model is thinking: the run is {state}, and we paid", (run["state"], store.paid), (state, []))
store = Store(share=100)
run = start(store, "ada", "shoes", 1042)
store.meanwhile = lambda: go_back(store) if not store.stopped() else None
wake(store, run, "wrong colour")
check("the same, and its answer was no: that doesn't count either", run["state"], "asleep")
wake(store, run, "dented box")
check("woken again, it gets its answer from", (store.answered, run["state"]), ("a broken product", "done"))

store = Store(share=10)
widen(store)
check("no alarms, and nobody has finished: the share is", store.rollout()["share"], 10)
for n in range(39):
    store.add_run(f"c{n}", "shoes", 1042, release="v42")["state"] = "done"
for n in range(60):
    store.add_run(f"d{n}", "shoes", 1042, release="v41")["state"] = "done"
    store.add_run(f"e{n}", "shoes", 1042, release="v42")
widen(store)
check("39 have finished on the new one, and 60 on the old one", store.rollout()["share"], 10)
store.runs[-1]["state"] = "done"
store.trouble.append("refunds are up")
widen(store)
check("40, and an alarm", store.rollout()["share"], 10)
store.trouble.clear()
widen(store)
check("40, and no alarm", store.rollout()["share"], 20)
store.set_rollout(share=80)
widen(store)
check("it never goes past", store.rollout()["share"], 100)
