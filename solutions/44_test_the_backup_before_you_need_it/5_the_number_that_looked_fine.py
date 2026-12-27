# Exercise 44.5: The number that looked fine (about 30 minutes)
#
# Build what would have rung in the bad hour, and in the ordinary one too.
#
# `Watch` counts what each route decides. The gateway calls `see(route, decision)` for
# every answer, and `decision` is `"approve"`, `"refuse"` or `"person"`.
#
# - Count each route by itself, in lots of 100. For the first 99 answers of a lot, `see`
#   returns `None`.
# - At the 100th it returns `"ring"` if 6 or fewer of the 100 went to a person, or if 37
#   or more did. Otherwise it returns `"fine"`. Then that route's next lot begins at 0.
#
# (With a usual share of 20 in 100, each of those limits is passed by bad luck less than
# once in 10,000 lots. With both, a healthy route rings about once in 24 days, at 300 lots
# a day.)
#
# `report(log)` is what goes to the manager. `log` is a list of `(route, decision)`.
# Return a dict with a line for each route in it, and one more line called `"all"`. A line
# looks like `{"answered": 150, "to_a_person": 0.02}`, with the share rounded to 3 places.
# For an empty log, `"all"` has 0 answers, and its share is `None`.

LOW, HIGH = 6, 37


class Watch:
    def __init__(self):
        self.lots = {}

    def see(self, route: str, decision: str) -> str | None:
        lot = self.lots.setdefault(route, [])
        lot.append(decision)
        if len(lot) < 100:
            return None
        people = lot.count("person")
        self.lots[route] = []
        return "fine" if LOW < people < HIGH else "ring"


def report(log: list[tuple[str, str]]) -> dict:
    lines = {"all": [decision for _, decision in log]}
    for route, decision in log:
        lines.setdefault(route, []).append(decision)
    return {
        name: {
            "answered": len(these),
            "to_a_person": round(
                these.count("person") / len(these), 3)
            if these else None,
        }
        for name, these in lines.items()
    }


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def lot(people, n=100, other="approve"):
    """n decisions, with the ones for a person spread out among them."""
    return ["person" if (i * people) % n < people else other for i in range(n)]


def rings(watch, route, decisions):
    return [watch.see(route, d) for d in decisions]


w = Watch()
check("99 answers: nothing yet", rings(w, "first", lot(20)[:99]), [None] * 99)
check("the 100th, with 20 for a person", w.see("first", "approve"), "fine")
for people, wanted in ((6, "ring"), (7, "fine"), (36, "fine"), (37, "ring"), (0, "ring")):
    check(f"a lot with {people} for a person", rings(Watch(), "first", lot(people))[-1], wanted)
check("20 for a person, and the rest refused", rings(Watch(), "first", lot(20, other="refuse"))[-1], "fine")
check("refusals aren't for a person", rings(Watch(), "first", lot(2, other="refuse"))[-1], "ring")

w = Watch()
got = rings(w, "first", lot(20) + lot(3) + lot(20))
check("three lots, and the second is bad", [got[99], got[199], got[299]], ["fine", "ring", "fine"])
check("and nothing in between", sum(x is not None for x in got), 3)

w, said = Watch(), []  # an ordinary hour: 1 answer in 20 comes from the backup
first, backup = iter(lot(20) * 29), iter(lot(2) * 2)
for i in range(3000):
    route, decision = ("backup", next(backup)) if i % 20 == 7 else ("first", next(first))
    if (word := w.see(route, decision)) is not None:
        said.append((route, word))
check("an ordinary hour: the first model's lots", [x for r, x in said if r == "first"], ["fine"] * 28)
check("and the backup's", [x for r, x in said if r == "backup"], ["ring"])
other = Watch()
check("a new Watch starts at 0", rings(other, "backup", lot(20))[-1], "fine")

log = [("first", d) for d in lot(20) * 28 + lot(10, n=50)] + [("backup", d) for d in lot(2) + lot(1, n=50)]
got = report(log)
check("all together it looks fine", got.get("all"), {"answered": 3000, "to_a_person": 0.191})
check("the first model", got.get("first"), {"answered": 2850, "to_a_person": 0.2})
check("the backup", got.get("backup"), {"answered": 150, "to_a_person": 0.02})
check("and no other lines", sorted(got), ["all", "backup", "first"])
check("two in three", report([("x", "person"), ("x", "refuse"), ("x", "person")])["x"], {"answered": 3, "to_a_person": 0.667})
check("an empty log", report([]), {"all": {"answered": 0, "to_a_person": None}})
