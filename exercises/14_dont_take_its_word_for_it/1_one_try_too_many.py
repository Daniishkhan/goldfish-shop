# Exercise 14.1: One try too many (about 5 minutes)
#
# Another weekend, another pile: 1,000 jobs, of which 300 can't be done by the model at
# all. It gets the other 700 right 70% of the time. The check passes one wrong job in ten.
#
# Set `TRIES` as high as it can go while the last try still adds more right jobs than
# wrong ones.

TRIES = 10  # <- change this number


def weekend(tries: int) -> list[tuple[int, int]]:
    """For each try, how many right and wrong jobs get a tick."""
    can, cannot, ticks = 700, 300, []
    for _ in range(tries):
        right = round(can * 0.7)
        wrong_can = round((can - right) * 0.1)
        wrong_cannot = round(cannot * 0.1)
        ticks.append((right, wrong_can + wrong_cannot))
        can -= right + wrong_can
        cannot -= wrong_cannot
    return ticks


for n, (right, wrong) in enumerate(weekend(TRIES), 1):
    print(f"try {n}: {right} right, {wrong} wrong")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


ticks = weekend(max(1, TRIES))
right, wrong = ticks[-1]
check(f"try {TRIES} adds more right jobs than wrong ones", right > wrong, True)
right, wrong = weekend(TRIES + 1)[-1]
check(f"and try {TRIES + 1} wouldn't", right > wrong, False)
