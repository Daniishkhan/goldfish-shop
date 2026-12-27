# Exercise 45.5: Stop, wait or wider? (about 30 minutes)
#
# Write the function that decides about the first group, so that it doesn't depend on
# who's looking at the dashboard. Each run looks like `{"release": "v42", "started": 12,
# "finished": 13, "bad": True}`. The times are in hours, and `finished` is `None` while
# the run is asleep.
#
# `verdict(runs, old, new, began, now, needed, slowest)` returns `"stop"`, `"wait"` or
# `"wider"`.
#
# - Only count runs that have finished, and that started at `began` or later. That goes
#   for both releases, so that they're compared over the same hours.
# - `"stop"`: each side has at least 40 of those, and the share that's bad on the new
#   release is higher than on the old one by more than 3 standard errors. With `n` and `m`
#   runs, and `p` for the share that's bad in both together, the standard error (about how
#   far apart two equal releases land by luck) is the square root of `p * (1 - p) * (1 / n
#   + 1 / m)`.
# - `"wider"`: it isn't `"stop"`, at least `needed` runs have finished on the new
#   release, and at least `slowest` hours have passed since `began`.
# - `"wait"`: anything else.

import math


def verdict(runs, old, new, began, now, needed, slowest):
    def results(release):
        return [run["bad"] for run in runs
                if run["release"] == release
                and run["finished"] is not None
                and run["started"] >= began]

    a, b = results(new), results(old)
    n, m = len(a), len(b)
    if n >= 40 and m >= 40:
        p = (sum(a) + sum(b)) / (n + m)
        error = math.sqrt(p * (1 - p) * (1 / n + 1 / m))
        if sum(a) / n - sum(b) / m > 3 * error:
            return "stop"
    if n >= needed and now - began >= slowest:
        return "wider"
    return "wait"


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def some(release, count, bad, started=12, finished=13):
    """So many runs, of which the first few are bad."""
    return [{"release": release, "started": started, "finished": finished, "bad": n < bad} for n in range(count)]


def ask(runs, now=14, needed=1139, slowest=120):
    return verdict(runs, "v41", "v42", began=12, now=now, needed=needed, slowest=slowest)


check("the opening story, with a small group, at two o'clock", ask(some("v42", 40, 24) + some("v41", 360, 108)), "stop")
check("nothing has finished yet", ask([]), "wait")
check("only the new one has finished runs", ask(some("v42", 60, 40)), "wait")
check("39 runs are too few, however bad they look", ask(some("v42", 39, 39) + some("v41", 360, 108)), "wait")
check("and so are 39 on the old one", ask(some("v42", 360, 300) + some("v41", 39, 0)), "wait")
check("a bit worse, but it could be luck", ask(some("v42", 40, 18) + some("v41", 360, 108)), "wait")
check("much better isn't a reason to stop", ask(some("v42", 400, 40) + some("v41", 400, 200)), "wait")
check("nothing is bad on either side", ask(some("v42", 50, 0) + some("v41", 50, 0)), "wait")

lucky = some("v41", 4000, 0, started=3, finished=4)
check("this morning's runs were easy, and they don't count", ask(lucky + some("v42", 100, 32) + some("v41", 100, 30)), "wait")
hard = some("v41", 4000, 3600, started=3, finished=4)
check("or hard, and they don't count either", ask(hard + some("v42", 100, 70) + some("v41", 100, 30)), "stop")
check("a run that started before we began isn't counted for the new one", ask(some("v42", 400, 400, started=11) + some("v41", 400, 100)), "wait")
asleep = some("v42", 3000, 0, finished=None)
check("runs that are asleep don't water it down", ask(asleep + some("v42", 40, 24) + some("v41", 360, 108)), "stop")
check("and they don't count as finished", ask(asleep + some("v42", 100, 2) + some("v41", 900, 18), now=300), "wait")

fine = some("v42", 1139, 23) + some("v41", 9000, 180)
check("enough runs, but the slow ones haven't had time", ask(fine, now=131), "wait")
check("five days, and enough runs", ask(fine, now=132), "wider")
check("one run too few", ask(fine[1:], now=200), "wait")
check("a small group is enough for this team", ask(some("v42", 200, 4) + some("v41", 900, 18), now=140, needed=200), "wider")
check("a quiet fault, and enough runs to see it", ask(some("v42", 1139, 57) + some("v41", 9000, 180), now=500), "stop")
check("a third release has nothing to do with it", ask(some("v42", 40, 13) + some("v41", 360, 108) + some("v40", 900, 0)), "wait")
