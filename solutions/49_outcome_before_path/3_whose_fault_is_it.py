# Exercise 49.3: Whose fault is it? (about 15 minutes)
#
# Each run is a dictionary with two answers in it: `found` (did the right page turn up?)
# and `right` (did the run end as it should?).
#
# - `blame` counts the runs of each kind, in a dictionary with these four keys:
#   `"right"` for found and right, `"model"` for found and wrong, `"search"` for not found
#   and wrong, and `"luck"` for not found and right. A kind with no runs is a 0.
# - `best_case` says what share of the runs would end right after a repair. With
#   `fix="search"` the page is always found, and the model uses it as well as it does now.
#   With `fix="model"` the search stays as it is, and the model never gets it wrong when
#   it has the page. Leave luck out: without the page, a run doesn't count as right. If no
#   run found the page, you can't know how well the model uses one, so the answer for
#   `"search"` is `None`.


def blame(runs: list[dict]) -> dict[str, int]:
    counts = {"right": 0, "model": 0, "search": 0, "luck": 0}
    for run in runs:
        if run["found"]:
            counts["right" if run["right"] else "model"] += 1
        else:
            counts["luck" if run["right"] else "search"] += 1
    return counts


def best_case(runs: list[dict], fix: str) -> float | None:
    counts = blame(runs)
    found = counts["right"] + counts["model"]
    if fix == "model":
        return found / len(runs)
    if found == 0:
        return None
    return counts["right"] / found


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def make(right, model, search, luck):
    kinds = [(True, True, right), (True, False, model), (False, False, search), (False, True, luck)]
    return [{"found": found, "right": ok} for found, ok, many in kinds for _ in range(many)]


def rounded(share):
    return share if share is None else round(share, 2)


before, after, blind = make(76, 4, 8, 12), make(76, 4, 20, 0), make(0, 0, 7, 3)
check("before the new line in the prompt", blame(before), {"right": 76, "model": 4, "search": 8, "luck": 12})
check("after it", blame(after), {"right": 76, "model": 4, "search": 20, "luck": 0})
check("a search that never finds the page", blame(blind), {"right": 0, "model": 0, "search": 7, "luck": 3})
check("a perfect model", rounded(best_case(after, "model")), 0.80)
check("a perfect search", rounded(best_case(after, "search")), 0.95)
check("luck doesn't count", (rounded(best_case(before, "model")), rounded(best_case(before, "search"))), (0.80, 0.95))
check("a good search and a poor model", (rounded(best_case(make(27, 18, 5, 0), "model")), rounded(best_case(make(27, 18, 5, 0), "search"))), (0.90, 0.60))
check("no page was ever found", (best_case(blind, "model"), best_case(blind, "search")), (0, None))
