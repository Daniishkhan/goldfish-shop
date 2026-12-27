# Exercise 52.5: A shadow run that can't hurt a customer (about 40 minutes)
#
# Write the two halves of a shadow run: the one that runs it, and the one that decides
# what people read.
#
# `shadow(request, old, new, tools, log)` answers one customer. `old` and `new` are the
# two versions. Each is a function that takes a request and some tools and gives back a
# reply.
#
# - Run the new version first, so that it sees the world before the old one changes it.
#   (In production you'd run the two side by side, so that the customer doesn't wait.) It
#   gets `ShadowTools`, and a deep copy of the request.
# - If the new version crashes, the customer mustn't notice.
# - Then run the old version with `LiveTools`, which does the real thing and writes it
#   down. The customer gets its reply.
# - Add one entry to `log`: a dictionary with the `request`, what `old` and `new` wanted
#   to do (each tool object has it in `wanted`), and `crashed`, which is `True` or
#   `False`.
#
# `to_read(log, limit)` gives the entries that are worth a person's time, `limit` of them
# at most.
#
# - Leave out the entries where both wanted the same things, in whatever order.
# - Those where the new version crashed always count, and come first.
# - After them, the biggest difference in money. That's the sum of every `amount` that
#   one version wanted, against the sum for the other. If two are equal, they stay in the
#   order in which they came.

from copy import deepcopy


def shadow(request, old, new, tools, log):
    pretend, live = ShadowTools(tools), LiveTools(tools)
    crashed = False
    try:
        new(deepcopy(request), pretend)
    except Exception:
        crashed = True
    asked = deepcopy(request)
    reply = old(request, live)
    log.append({"request": asked, "old": live.wanted,
                "new": pretend.wanted, "crashed": crashed})
    return reply


def to_read(log, limit):
    def money(wanted):
        return sum(inputs.get("amount", 0)
                   for _, inputs in wanted)

    def differ(entry):
        old, new = entry["old"], entry["new"]
        same = (len(old) == len(new)
                and all(old.count(w) == new.count(w)
                        for w in old))
        return entry["crashed"] or not same

    def first(entry):
        gap = abs(money(entry["old"]) - money(entry["new"]))
        return (not entry["crashed"], -gap)

    return sorted(filter(differ, log), key=first)[:limit]


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


READS = {"find_customer", "read_meter", "find_tariff"}


class LiveTools:
    """Does the real thing, and writes down every change that it makes."""

    def __init__(self, tools):
        self.tools, self.wanted = tools, []

    def call(self, name, **inputs):
        if name not in READS:
            self.wanted.append((name, inputs))
        return self.tools.call(name, **inputs)


class ShadowTools(LiveTools):
    """Looks things up, and only writes down the rest."""

    def call(self, name, **inputs):
        if name in READS:
            return self.tools.call(name, **inputs)
        self.wanted.append((name, inputs))
        return "done"


class Company:
    """The real tools: two customers, who paid the same bill two and three times."""

    def __init__(self):
        self.extra, self.done = {7: 60, 8: 120}, []

    def call(self, name, **inputs):
        if name == "find_customer":
            return {"paid too much": self.extra[inputs["customer"]]}
        self.done.append((name, inputs))
        if name == "add_credit":
            self.extra[inputs["customer"]] -= inputs["amount"]
        return "done"


def old(request, tools):
    """Gives one payment back, and writes."""
    too_much = tools.call("find_customer", customer=request["customer"])["paid too much"]
    if too_much:
        tools.call("add_credit", customer=request["customer"], amount=60)
    tools.call("send_letter", customer=request["customer"])
    return "You'll get $60 back."


def new(request, tools):
    """Gives everything back, and writes first."""
    tools.call("send_letter", customer=request["customer"])
    too_much = tools.call("find_customer", customer=request["customer"])["paid too much"]
    if too_much:
        tools.call("add_credit", customer=request["customer"], amount=too_much)
    return f"You'll get ${too_much} back."


def breaks(request, tools):
    tools.call("add_credit", customer=request["customer"], amount=5)
    raise KeyError("meter")


def scribbles(request, tools):
    request["customer"], request["tags"][0] = 8, "scribbled on"
    return "Hello."


def tidies(request, tools):
    request["tags"].clear()
    return old(request, tools)


company, log = Company(), []
credit, letter = ("add_credit", {"customer": 7, "amount": 60}), ("send_letter", {"customer": 7})
request = {"customer": 7, "tags": ["bill"]}
check("the customer gets the old version's reply", shadow(request, old, new, company, log), "You'll get $60 back.")
check("only the old version did anything", company.done, [credit, letter])
check("and both are written down", log, [{"request": {"customer": 7, "tags": ["bill"]}, "old": [credit, letter], "new": [letter, credit], "crashed": False}])
check("a new version that crashes isn't noticed", shadow({"customer": 8, "tags": ["bill"]}, old, breaks, company, log), "You'll get $60 back.")
check("but it's in the log", (log[1]["crashed"], log[1]["new"], len(log[1]["old"])), (True, [("add_credit", {"customer": 8, "amount": 5})], 2))
company, request = Company(), {"customer": 7, "tags": ["bill"]}
shadow(request, old, scribbles, company, [])
check("a new version that changes the request can't reach the old one", (request, company.done), ({"customer": 7, "tags": ["bill"]}, [credit, letter]))
log = []
shadow({"customer": 7, "tags": ["bill"]}, tidies, new, Company(), log)
check("the log has the request as the customer sent it", log[0]["request"], {"customer": 7, "tags": ["bill"]})


def entry(name, old=(), new=(), crashed=False):
    return {"request": name, "old": [("add_credit", {"amount": n}) for n in old], "new": [("add_credit", {"amount": n}) for n in new], "crashed": crashed}


def names(log, limit=99):
    return [e["request"] for e in to_read(log, limit)]


swapped = {"request": "another order", "old": [credit, letter], "new": [letter, credit], "crashed": False}
one_letter_more = {"request": "a second letter", "old": [credit, letter], "new": [credit, letter, letter], "crashed": False}
other_letter = {"request": "twice the wrong one", "old": [credit, letter, letter], "new": [credit, credit, letter], "crashed": False}
log = [entry("same", [60], [60]), entry("small", [60], [65]), entry("big", [60], [120]), entry("nothing at all"), swapped, entry("less", [400], [10]), entry("small too", [5], [])]
before = deepcopy(log)
check("what they agree on isn't read, and the most money comes first", names(log), ["less", "big", "small", "small too"])
check("two at most", names(log, 2), ["less", "big"])
check("the log is as it was", log, before)
check("a second letter costs nothing, and still counts", names([swapped, one_letter_more]), ["a second letter"])
check("the same tools, a different number of times", names([other_letter]), ["twice the wrong one"])
check("two credits against one of the same size", names([entry("split", [30, 30], [60])]), ["split"])
check("a crash comes before any money", names([entry("money", [0], [900]), entry("crash", [], [], crashed=True)]), ["crash", "money"])
check("even if it had wanted the same until then", names([entry("late crash", [60], [60], crashed=True)]), ["late crash"])
