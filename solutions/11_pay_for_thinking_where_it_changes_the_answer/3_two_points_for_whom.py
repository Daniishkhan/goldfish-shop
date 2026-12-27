# Exercise 11.3: Two points for whom? (about 15 minutes)
#
# `rows` has one entry for each question in the eval: its kind, whether the answer was
# right without thinking, and whether it was right with it. For example `("cover", False,
# True)`.
#
# Write `compare(rows)`. It returns a dict with one entry for each kind, and each entry is
# a tuple `(fixed, broke, verdict)`:
#
# - `fixed`: how many were wrong without thinking and right with it
# - `broke`: how many were right without it and wrong with it
# - `verdict`: `"helps"` if it fixed more than it broke, `"hurts"` if it broke more, and
#   `"can't tell"` if a split like that comes up by luck 5% of the time or more
#
# `luck` is the function from the chapter.

from math import comb


def luck(fixed, broke):
    """How often a fair coin gives a split this uneven."""
    n, most = fixed + broke, max(fixed, broke)
    tail = sum(comb(n, k) for k in range(most, n + 1)) / 2**n
    return min(1.0, 2 * tail)


def compare(rows):
    found = {}
    for kind in {row[0] for row in rows}:
        pairs = [row[1:] for row in rows if row[0] == kind]
        fixed = pairs.count((False, True))
        broke = pairs.count((True, False))
        if luck(fixed, broke) >= 0.05:
            verdict = "can't tell"
        else:
            verdict = "helps" if fixed > broke else "hurts"
        found[kind] = (fixed, broke, verdict)
    return found


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def some(kind, both, fixed, broke, neither):
    return [(kind, True, True)] * both + [(kind, False, True)] * fixed + [(kind, True, False)] * broke + [(kind, False, False)] * neither


rows = some("cover", 52, 28, 8, 12) + some("hours", 400, 7, 8, 9) + some("forms", 300, 2, 14, 5)
rows += some("claims", 40, 5, 0, 3) + some("payments", 90, 0, 0, 2) + some("complaints", 30, 6, 0, 4)
rows = rows[::7] + [row for i, row in enumerate(rows) if i % 7]
got = compare(rows)
check("which kinds are in it", sorted(got), ["claims", "complaints", "cover", "forms", "hours", "payments"])
check("questions about cover", got["cover"], (28, 8, "helps"))
check("the opening hours", got["hours"], (7, 8, "can't tell"))
check("forms: thinking made them worse", got["forms"], (2, 14, "hurts"))
check("five fixed and none broken can still be luck", got["claims"], (5, 0, "can't tell"))
check("six and none is a little too many for that", got["complaints"], (6, 0, "helps"))
check("payments: it changed nothing", got["payments"], (0, 0, "can't tell"))
