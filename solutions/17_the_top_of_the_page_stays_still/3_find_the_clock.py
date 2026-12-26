# Exercise 17.3: Find the clock
#
# Write `shared_prefix(a, b)`: how many cards are the same in both, counting from the top
# and stopping at the first that differs. Then use it to write `stays_still(before,
# after)`, which is true if nothing that was sent before has been changed.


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


step_1 = ["tools", "rules", "a sign, please"]
step_2 = step_1 + ["which languages?"]
clock_1 = ["tools", "it's 09:41", "rules"]
clock_2 = ["tools", "it's 09:42", "rules", "a sign"]

check("one card added", shared_prefix(step_1, step_2), 3)
check("a clock in second place", shared_prefix(clock_1, clock_2), 1)
check("nothing in common", shared_prefix(["a"], ["b", "a"]), 0)
check("adding is fine", stays_still(step_1, step_2), True)
check("a clock isn't", stays_still(clock_1, clock_2), False)
check("nor is cutting the end off", stays_still(step_2, step_1), False)
