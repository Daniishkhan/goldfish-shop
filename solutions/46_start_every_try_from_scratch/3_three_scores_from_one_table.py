# Exercise 46.3: Three scores from one table (about 20 minutes)
#
# `results` has a list for each task, with `True` or `False` for each try. Write the three
# scores from the chapter. Each is a number from 0 to 1, and you can leave it unrounded.
#
# - `one_try(results)`: the chance that a single try is right
# - `at_least_once(results, k)`: the chance that, of `k` tries at the same task, at
#   least one is right
# - `every_time(results, k)`: the chance that all `k` are
#
# A task counts as one task, however many tries it had, so work out the score for each
# task first, and then take the average over the tasks. There can be more tries than `k`.
# Use them all, by counting: of all the ways to pick `k` of a task's tries, in which share
# is every one right? If any task has fewer than `k` tries, raise a `ValueError`.

from math import comb

Table = dict[str, list[bool]]  # for each task, its tries


def one_try(results: Table) -> float:
    return every_time(results, 1)


def every_time(results: Table, k: int) -> float:
    scores = []
    for tries in results.values():
        if len(tries) < k:
            raise ValueError(f"fewer than {k} tries")
        scores.append(comb(sum(tries), k) / comb(len(tries), k))
    return sum(scores) / len(scores)


def at_least_once(results: Table, k: int) -> float:
    wrong = {t: [not x for x in r] for t, r in results.items()}
    return 1 - every_time(wrong, k)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def tries(right, of):
    return [i < right for i in range(of)]


def near(what, got, wanted):
    check(what, round(got, 4) if isinstance(got, (int, float)) else got, wanted)


def refuses(function, results, k):
    try:
        function(results, k)
    except ValueError:
        return "ValueError"
    return "no error"


one = {"stolen": tries(4, 5)}
near("one task, 4 of 5: one try", one_try(one), 0.8)
near("all five", every_time(one, 5), 0.0)
near("all three, of the five", every_time(one, 3), 0.4)
near("at least one of two", at_least_once(one, 2), 1.0)
near("the same tries in another order", every_time({"stolen": tries(4, 5)[::-1]}, 3), 0.4)

shaky = {f"task {i}": tries(8, 10) for i in range(5)}
steady = {f"task {i}": tries(10 if i else 0, 10) for i in range(5)}
near("shaky: one try", one_try(shaky), 0.8)
near("steady: one try", one_try(steady), 0.8)
near("shaky: all three", every_time(shaky, 3), 0.4667)
near("steady: all three", every_time(steady, 3), 0.8)
near("steady: at least one of three", at_least_once(steady, 3), 0.8)
near("one good try in ten: at least one of three", at_least_once({"hard": tries(1, 10)}, 3), 0.3)

uneven = {"a": tries(1, 2), "b": tries(6, 6)}
near("2 tries at one task and 6 at another: one try", one_try(uneven), 0.75)
near("both of two", every_time(uneven, 2), 0.5)
near("at least one of two", at_least_once(uneven, 2), 1.0)
check("three tries can't be picked from two, so every_time says", refuses(every_time, uneven, 3), "ValueError")
check("and so does at_least_once", refuses(at_least_once, uneven, 3), "ValueError")
