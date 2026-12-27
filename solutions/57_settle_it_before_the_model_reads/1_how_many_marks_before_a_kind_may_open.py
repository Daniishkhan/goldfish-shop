# Exercise 57.1: How many marks before a kind may open? (about 5 minutes)
#
# The parcel company wants to let its assistant answer questions about customs duty by
# itself. Before that, people mark a sample of its answers. Say that they find no mistake
# at all. That still isn't proof: a small sample can miss a kind of mistake that's there.
#
# `worst_case` says how bad things can still be when nothing was found. Set `MARKS` so
# that 1% wrong, or worse, can be ruled out. The customs desk has 11 hours for it, at two
# minutes an answer.

MARKS = 300  # <- change this number


def worst_case(marked: int) -> float:
    """No mistakes found. What share could still be wrong?"""
    return 1 - 0.05 ** (1 / marked)  # 95% sure


print(f"{MARKS} marked, none wrong:",
      f"it can still be {worst_case(MARKS):.1%}")
print(f"that takes {MARKS * 2 / 60:.1f} hours")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("1% wrong is ruled out", worst_case(MARKS) < 0.01, True)
check("it fits in 11 hours", MARKS * 2 <= 11 * 60, True)
