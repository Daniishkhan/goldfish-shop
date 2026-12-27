# Exercise 11.5: Pick the setting for each kind (about 30 minutes)
#
# You've run the eval with every setting, and now you have to choose.
# `results[kind][setting]` looks like this: `{"right": 172, "asked": 180, "seconds": [1.2,
# 0.9, …], "cents": 0.14}`. That's how many it got right, out of how many, how long each
# question took, and the average cost of one.
#
# `plan(results, most_seconds)` returns a dict with one setting for each kind. A setting
# is good enough if both of these are true:
#
# - Its share of right answers is at most 2 points below the best share that any setting
#   got for that kind, fast or slow.
# - At least 95% of its questions took `most_seconds` or less.
#
# Take the cheapest one that's good enough. If there's none, the kind gets `None`, which
# means that you can't do it while the customer waits.
#
# `saved(chosen, one, results, a_day)` says which share of the money the plan saves,
# compared with using the setting `one` for everything. `a_day` is how many questions of
# each kind there are in a day. Leave kinds that got `None` out of both sides. Round to 2
# places.


def plan(results, most_seconds):
    chosen = {}
    for kind, settings in results.items():
        share = {name: r["right"] / r["asked"]
                 for name, r in settings.items()}
        best = max(share.values())
        good = []
        for name, r in settings.items():
            waits = r["seconds"]
            in_time = sum(s <= most_seconds for s in waits)
            quick = in_time >= 0.95 * len(waits)
            if quick and share[name] >= best - 0.02:
                good.append((r["cents"], name))
        chosen[kind] = min(good)[1] if good else None
    return chosen


def saved(chosen, one, results, a_day):
    ours = theirs = 0
    for kind, setting in chosen.items():
        if setting is not None:
            n, costs = a_day[kind], results[kind]
            ours += n * costs[setting]["cents"]
            theirs += n * costs[one]["cents"]
    return round(1 - ours / theirs, 2)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def result(right, asked, cents, usual, slow=0, slow_ones=0, of=40):
    return {"right": right, "asked": asked, "cents": cents, "seconds": [slow] * slow_ones + [usual] * (of - slow_ones)}


results = {
    "hours": {
        "big, max": result(171, 180, 5.4, 52),
        "big, medium": result(173, 180, 1.5, 3.5),
        "small": result(172, 180, 0.14, 1.0),
    },
    "cover": {
        "big, max": result(86, 100, 13.4, 150),
        "big, medium": result(85, 100, 2.9, 18, slow=70, slow_ones=2),
        "small": result(60, 100, 0.14, 1.0),
    },
    "complaints": {  # the big model at medium is good enough, and 3 in 40 take too long
        "small": result(30, 60, 0.14, 1.0),
        "big, medium": result(54, 60, 2.9, 20, slow=61, slow_ones=3),
        "huge, low": result(53, 60, 3.4, 9),
        "big, max": result(54, 60, 9.9, 140),
    },
    "two policies": {  # only the slowest one is any good
        "small": result(20, 50, 0.14, 1.0),
        "big, medium": result(38, 50, 3.1, 25),
        "big, max": result(45, 50, 15.0, 170),
    },
}
chosen = plan(results, 60)
check("the opening hours", chosen.get("hours"), "small")
check("cover: 1 in 20 takes 70 seconds, and that's allowed", chosen.get("cover"), "big, medium")
check("complaints: 3 in 40 is too many", chosen.get("complaints"), "huge, low")
check("two policies: the good one is too slow, and the quick ones aren't good", chosen.get("two policies", "missing"), None)
check("with 200 seconds, two policies gets", plan(results, 200)["two policies"], "big, max")
check("with 17 seconds, cover gets", plan(results, 17)["cover"], None)
check("exactly on time is in time", plan({"a": {"x": result(9, 10, 1, 20)}}, 20), {"a": "x"})
tight = {"a": {"cheap": result(90, 100, 1, 2), "dear": result(93, 100, 2, 2), "middle": result(275, 300, 1.5, 2)}}
check("3 points below isn't good enough, and 1.3 points is", plan(tight, 5), {"a": "middle"})

bigger = {"a": {"x": result(45, 50, 1, 2), "y": result(80, 100, 2, 2)}}
check("45 of 50 is better than 80 of 100", plan(bigger, 5), {"a": "x"})

a_day = {"hours": 30_000, "cover": 4_000, "complaints": 1_000, "two policies": 500}
check("saved, against the big model at max", saved(chosen, "big, max", results, a_day), 0.91)
check("saved, against the big model at medium", saved(chosen, "big, medium", results, a_day), 0.68)
check("saved, if we change nothing", saved({"hours": "small", "cover": None}, "small", results, a_day), 0.0)
