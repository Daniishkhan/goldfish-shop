# Exercise 55.3: Where do your next ten hours go? (about 25 minutes)
#
# Write the sum behind "The hole".
#
# - `loop_chance(rounds, forgiven=0)` takes a list with the chance of passing each
#   round, like `[0.9, 0.8]`. It returns the chance that at most `forgiven` of them end in
#   a no. The rounds don't influence each other.
# - `work_on(rounds, gains, forgiven=0)` takes two dicts with the same names.
#   `gains["coding"]` is what ten hours of practice would add to coding. A round can't go
#   over 1. Return the name of the round where those ten hours raise `loop_chance` most.


def loop_chance(rounds, forgiven=0):
    noes = [1.0]  # the chance of 0 noes so far, then of 1, …
    for p in rounds:
        after = [0.0] * (len(noes) + 1)
        for n, chance in enumerate(noes):
            after[n] += chance * p
            after[n + 1] += chance * (1 - p)
        noes = after
    return sum(noes[: forgiven + 1])


def work_on(rounds, gains, forgiven=0):
    def after(name):
        better = min(1, rounds[name] + gains[name])
        return loop_chance(
            {**rounds, name: better}.values(), forgiven)

    return max(rounds, key=after)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def near(x):
    return round(x, 4)


check("one round", near(loop_chance([0.7])), 0.7)
check("five rounds at 80%, and all have to say yes", near(loop_chance([0.8] * 5)), 0.3277)
check("five rounds at 80%, and one no is forgiven", near(loop_chance([0.8] * 5, 1)), 0.7373)
mine = {"recruiter": 0.9, "coding": 0.9, "design": 0.8, "manager": 0.4, "values": 0.9}
check("the engineer in the chapter", near(loop_chance(list(mine.values()))), 0.2333)
check("and with one no forgiven", near(loop_chance(list(mine.values()), 1)), 0.7193)
check("three different rounds, two noes forgiven", near(loop_chance([0.5, 0.6, 0.9], 2)), 0.98)
check("as many noes as there are rounds", near(loop_chance([0.5, 0.6], 2)), 1.0)
check("a round that can't go wrong", near(loop_chance([1.0, 0.5, 0.5], 1)), 0.75)

same = dict.fromkeys(mine, 0.1)
check("ten points anywhere: the weakest round", work_on(mine, same), "manager")
check("ten points anywhere, and one no is forgiven", work_on(mine, same, 1), "design")
check("the weakest round, but practice hardly helps it", work_on(mine, {**same, "manager": 0.02}), "design")
check("the biggest gain isn't in the right place", work_on({"a": 0.9, "b": 0.3, "c": 0.8}, {"a": 0.1, "b": 0.06, "c": 0.07}), "b")
check("a round can't go over 100%", work_on({"a": 0.95, "b": 0.6}, {"a": 0.5, "b": 0.05}), "b")
check("and it isn't always the lowest", work_on({"a": 0.5, "b": 0.8}, {"a": 0.05, "b": 0.15}), "b")
check("your own numbers are left as they were", mine["manager"], 0.4)
