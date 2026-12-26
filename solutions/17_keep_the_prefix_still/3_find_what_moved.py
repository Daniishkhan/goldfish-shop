# Exercise 17.3: Find what moved
#
# Write `shared_prefix(a, b)`: how many parts are the same in both requests, counting from
# the start and stopping at the first that differs. Then use it to write
# `stays_still(before, after)`, which is true if nothing that was sent before has been
# changed.


def shared_prefix(a: list[str], b: list[str]) -> int:
    count = 0
    for one, other in zip(a, b):
        if one != other:
            break
        count += 1
    return count


def stays_still(before: list[str], after: list[str]) -> bool:
    return shared_prefix(before, after) == len(before)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


step_1 = ["tools", "system", "refund order 812"]
step_2 = step_1 + ["why was it late?"]
time_1 = ["tools", "it's 09:41:07", "system"]
time_2 = ["tools", "it's 09:42:07", "system", "refund"]

check("one message added", shared_prefix(step_1, step_2), 3)
check("a time in second place", shared_prefix(time_1, time_2), 1)
check("nothing in common", shared_prefix(["a"], ["b", "a"]), 0)
check("adding is fine", stays_still(step_1, step_2), True)
check("a new time isn't", stays_still(time_1, time_2), False)
check("nor is cutting the end off", stays_still(step_2, step_1), False)
