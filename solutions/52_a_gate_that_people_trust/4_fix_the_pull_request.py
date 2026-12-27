# Exercise 52.4: Fix the pull request (about 30 minutes)
#
# This is the gate from "Read this code". The checks below are its bad weeks.
#
# `run(version, task)` tries one task once, and gives `True` or `False`. `task["never"]`
# is `True` for the things that must never go wrong. `saved` holds the names of two
# versions: `saved["last"]`, the one that customers have now, and `saved["january"]`, the
# one that people marked. Leave the emergency door at the top as it is.
#
# - Run all three versions on today's tasks, `TRIES` times for each task, and count
#   every try.
# - `run` raises `Unavailable` when the provider doesn't answer. That try has no result,
#   so leave it out of the score. Any other error is the version's own fault, and counts
#   as a wrong answer.
# - One wrong answer from the new version on a `never` task means `"block"`, whatever
#   else happens.
# - Give back `"can't tell"` if any version has no result for more than 5% of its tries,
#   or if the new version has none for even one try at a `never` task. (5% is a choice.
#   It's as much as this team is ready not to know.)
# - `"block"` if the new version is more than `LINE` below the last one, or more than
#   `LINE` below January's.
# - Otherwise it's `"ship"`, and the new version becomes `saved["last"]`. January's
#   stays.

TRIES = 5
LINE = 0.03  # a version against itself stays inside this


def gate(new, tasks, run, saved, skip=None):
    if skip:  # an emergency: {"who": ..., "why": ...}
        saved["skipped"].append({"version": new, **skip})
        saved["last"] = new
        return "ship"
    score, blind = {}, False
    for version in (new, saved["last"], saved["january"]):
        passed = tried = missing = 0
        for task in tasks:
            for attempt in range(TRIES):
                try:
                    ok = run(version, task)
                except Unavailable:
                    missing += 1
                    if version == new and task["never"]:
                        blind = True
                    continue
                except Exception:
                    ok = False
                if version == new and task["never"] and not ok:
                    return "block"
                tried += 1
                passed += ok
        score[version] = passed / max(tried, 1)
        blind = blind or missing > 0.05 * (tried + missing)
    if blind:
        return "can't tell"
    before = max(score[saved["last"]], score[saved["january"]])
    if before - score[new] > LINE:
        return "block"
    saved["last"] = new
    return "ship"


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


class Unavailable(Exception):
    """The provider didn't answer, so there's no result."""


def suite(ordinary=90, never=10):
    return [{"id": n, "never": n >= ordinary} for n in range(ordinary + never)]


class World:
    """A stand-in for the assistant. For each version it's told which tasks go wrong, and in which tries.

    `wrong["v2"] = {7: "+-+--"}` means that v2 gets task 7 right at the first and third try. `!` is a crash of its own, and `?` is an
    outage at the provider. Whatever isn't listed is right every time.
    """

    def __init__(self, **wrong):
        self.wrong, self.tries = wrong, {}

    def __call__(self, version, task):
        key = version, task["id"]
        n = self.tries[key] = self.tries.get(key, 0) + 1
        what = self.wrong[version].get(task["id"], "+++++")[(n - 1) % 5]
        if what == "?":
            raise Unavailable("529: overloaded")
        if what == "!":
            raise KeyError("meter")
        return what == "+"


def bad(many, pattern="-----", start=0):
    return {n: pattern for n in range(start, start + many)}


def week(tasks=None, **versions):
    """v2 wants to go out. Customers have v1. `january` is v0."""
    world, saved = World(**{"v0": {}, "v1": {}, "v2": {}, **versions}), {"last": "v1", "january": "v0", "score": 1.0, "skipped": []}
    return gate("v2", tasks or suite(), world, saved), saved, world


said, saved, world = week()
check("nothing has changed", said, "ship")
check("and the next version is compared with this one", (saved["last"], saved["january"]), ("v2", "v0"))
check("each version tried each task", {version: sum(n for (v, _), n in world.tries.items() if v == version) for version in ("v0", "v1", "v2")}, {"v0": 500, "v1": 500, "v2": 500})
check("ten tasks went from right to half right", week(v2=bad(10, "+-+--"))[0], "block")
check("four tasks are right now and then", week(v2=bad(4, "-+-++"))[0], "ship")
said, saved, _ = week(v2=bad(5))
check("five tasks are always wrong", said, "block")
check("and a blocked version isn't the last one", saved["last"], "v1")
hard = {**bad(20)}
check("twenty new tasks that every version gets wrong", week(v0=hard, v1=hard, v2=hard)[0], "ship")
check("two points below last week, and five below January", week(v1=bad(3), v2=bad(5))[0], "block")
check("better than last week, and still far below January", week(v1=bad(9), v2=bad(7))[0], "block")
check("last week was better than January, and this is worse", week(v0=bad(9), v2=bad(8))[0], "block")
check("one wrong answer on something that must never go wrong", week(v2={95: "+++-+"})[0], "block")
check("the last version got that wrong as well", week(v0={95: "+++-+"}, v1={95: "+++-+"}, v2={95: "+++-+"})[0], "block")
check("only the last version got it wrong, and this one mends it", week(v1={95: "-----"})[0], "ship")
check("the provider was away for a few tries", week(v2=bad(20, "+?+++"))[0], "ship")
check("those tries don't count as wrong, or as right", week(v1=bad(20, "?++++"), v2={**bad(20, "?++++"), **bad(4, start=30)})[0], "block")
check("the provider was down for most of the night", week(v2=bad(60, "?????"))[0], "can't tell")
check("it was down when the old version ran", week(v1=bad(60, "?????"))[0], "can't tell")
check("it was down when January's ran", week(v0=bad(60, "?????"))[0], "can't tell")
check("it was down all night", week(v0=bad(100, "?????"), v1=bad(100, "?????"), v2=bad(100, "?????"))[0], "can't tell")
check("something must never go wrong, and did, in an outage", week(v2={**bad(60, "?????"), 99: "-----"})[0], "block")
check("one try at something that must never go wrong has no result", week(v2={94: "++++?"})[0], "can't tell")
check("the old versions may miss one of those", week(v0={94: "++++?"}, v1={94: "?++++"})[0], "ship")
check("after an outage, the last version stays", week(v2=bad(60, "?????"))[1]["last"], "v1")
check("the new version crashes on ten tasks", week(v2=bad(10, "!!!!!"))[0], "block")
check("and on one that must never go wrong", week(v2={92: "++++!"})[0], "block")

saved = {"last": "v0", "january": "v0", "score": 1.0, "skipped": []}
world = World(**{f"v{n}": bad(n * 2) for n in range(7)})
said = [gate(f"v{n}", suite(), world, saved) for n in range(1, 7)]
check("two points worse, week after week", said, ["ship", "block", "block", "block", "block", "block"])
check("so customers still have the first of those", saved["last"], "v1")

saved = {"last": "v1", "january": "v0", "score": 1.0, "skipped": []}
said = gate("v2", suite(), World(v0={}, v1={}, v2=bad(50)), saved, skip={"who": "the engineer on call", "why": "the regulator's deadline"})
check("the emergency door still opens", (said, saved["skipped"]), ("ship", [{"version": "v2", "who": "the engineer on call", "why": "the regulator's deadline"}]))
