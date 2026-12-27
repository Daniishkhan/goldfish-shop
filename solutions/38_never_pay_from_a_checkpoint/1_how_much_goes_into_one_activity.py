# Exercise 38.1: How much goes into one activity? (about 5 minutes)
#
# The hardest claims take 120 steps, and each step adds 20 KB to the conversation. Every
# activity is given the whole conversation so far, does a few steps, and gives back what
# it learned. Nothing is saved until it's done.
#
# Few steps in each activity make a huge history. Many steps mean that a crash throws a
# lot away. Set `STEPS_IN_ONE` so that the history stays under the 10 MB where Temporal
# starts to warn, and a crash loses at most 20 finished steps.

STEPS_IN_ONE = 20  # <- change this number


def history_kb(steps: int, in_one: int) -> int:
    size, talk = 0, 20  # the claim itself is 20 KB
    for start in range(0, steps, in_one):
        done = min(in_one, steps - start)
        size += talk + 20 * done  # goes in, comes back
        talk += 20 * done
    return size


size = history_kb(120, STEPS_IN_ONE) / 1024
print(f"history: {size:.1f} MB")
print(f"a crash loses up to {STEPS_IN_ONE - 1} steps")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("the history is under 10 MB", history_kb(120, STEPS_IN_ONE) < 10 * 1024, True)
check("a crash loses at most 20 finished steps", 0 <= STEPS_IN_ONE - 1 <= 20, True)
