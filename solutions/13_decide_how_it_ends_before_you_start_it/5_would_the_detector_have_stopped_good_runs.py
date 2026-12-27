# Exercise 13.5: Would the detector have stopped good runs? (about 30 minutes)
#
# Before you switch a detector on, try it on runs that are over. Each of last month's runs
# is a dict: `{"id": 7, "right": True, "steps": [(5, True), (5, False)]}`. `right` is what
# a person said about its answer. Each step has its cost in cents, and whether it brought
# news.
#
# The rule: after `quiet` steps in a row without news, the run is stopped. A stopped run
# never gets to its answer, even if the rule fires on its last step.
#
# `try_rule(runs, quiet)` returns a dict:
#
# - `lost`: the ids of the runs that were right, and that the rule would have stopped
# - `caught`: the ids of the other runs that it would have stopped
# - `saved`: what the steps after the stop cost, in cents, in the caught runs only
#
# `best_rule(runs, may_lose)` tries `quiet` from 2 to 20. It returns the smallest that
# would lose no more than that share of the runs that were right (0.01 is one in a
# hundred), or `None` if there isn't one. If none of the runs were right, you can't tell
# what a rule would cost, so that's `None` too.


def try_rule(runs: list[dict], quiet: int) -> dict:
    lost, caught, saved = [], [], 0
    for run in runs:
        in_a_row = 0
        for n, (cost, news) in enumerate(run["steps"], 1):
            in_a_row = 0 if news else in_a_row + 1
            if in_a_row == quiet:
                if run["right"]:
                    lost.append(run["id"])
                else:
                    caught.append(run["id"])
                    saved += sum(c for c, _ in run["steps"][n:])
                break
    return {"lost": lost, "caught": caught, "saved": saved}


def best_rule(runs: list[dict], may_lose: float) -> int | None:
    right = sum(run["right"] for run in runs)
    if not right:
        return None
    for quiet in range(2, 21):
        lost = try_rule(runs, quiet)["lost"]
        if len(lost) <= may_lose * right:
            return quiet
    return None


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def steps(pattern, cost=5):
    """"n" brought news, and "." didn't."""
    return [(cost, letter == "n") for letter in pattern]


def run(id, right, pattern, cost=5):
    return {"id": id, "right": right, "steps": steps(pattern, cost)}


runs = [
    run(1, True, "nnnn"),
    run(2, True, "nn..n...nn"),
    run(3, False, "n" + "." * 20),
    run(4, False, "nn.n.n.n.n"),
    run(5, True, "nnn..."),
    run(6, False, "...n....", cost=7),
]
check("three in a row", try_rule(runs, 3), {"lost": [2, 5], "caught": [3, 6], "saved": 17 * 5 + 5 * 7})
check("four in a row", try_rule(runs, 4), {"lost": [], "caught": [3, 6], "saved": 16 * 5})
check("five in a row", try_rule(runs, 5), {"lost": [], "caught": [3], "saved": 15 * 5})
check("thirty in a row", try_rule(runs, 30), {"lost": [], "caught": [], "saved": 0})
uneven = [{"id": 9, "right": False, "steps": [(1, True), (2, False), (4, False), (8, False), (16, True)]}]
check("steps that don't cost the same", try_rule(uneven, 2), {"lost": [], "caught": [9], "saved": 24})
check("no runs at all", try_rule([], 3), {"lost": [], "caught": [], "saved": 0})

check("lose none of them", best_rule(runs, 0), 4)
check("lose a third of the right ones", best_rule(runs, 0.34), 4)
check("lose two in three", best_rule(runs, 0.67), 2)
many = [run(n, True, "n" + "." * (n % 10) + "n") for n in range(100)] + [run(100 + n, False, "." * 30) for n in range(50)]
check("a hundred right ones, and 1 in 10 may go", best_rule(many, 0.1), 9)
check("none may go", best_rule(many, 0), 10)
check("half may go", best_rule(many, 0.5), 5)
check("a good run with 25 quiet steps: there's no such rule", best_rule([run(1, True, "." * 25 + "n")], 0), None)
check("a good run with 20", best_rule([run(1, True, "." * 20 + "n")], 0), None)
check("and with 19", best_rule([run(1, True, "." * 19 + "n")], 0), 20)
check("nothing was right, so you can't tell", best_rule([run(1, False, "....")], 0.5), None)
