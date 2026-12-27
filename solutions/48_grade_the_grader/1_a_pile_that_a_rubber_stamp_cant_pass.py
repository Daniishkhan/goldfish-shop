# Exercise 48.1: A pile that a rubber stamp can't pass (about 5 minutes)
#
# The experts have time to mark 200 answers. If you pick them at random, about 20 will be
# wrong ones, and with a pile like that, a judge that passes everything gets over the bar.
#
# You can choose what goes in the pile. Set `WRONG_ONES` so that the stamp is turned away,
# the real judge gets in, and you know to within 10 points how many of the wrong answers
# it catches.

PILE = 200
BAR = 0.80  # a judge has to agree with the experts this often

WRONG_ONES = 100  # <- change this number


def agrees(catches: float, false_alarms: float) -> float:
    right_ones = PILE - WRONG_ONES
    on_right_ones = right_ones * (1 - false_alarms)
    return (on_right_ones + WRONG_ONES * catches) / PILE


stamp = agrees(catches=0, false_alarms=0)
judge = agrees(catches=0.70, false_alarms=1 / 30)
margin = 1.96 * (0.70 * 0.30 / WRONG_ONES) ** 0.5
print(f"agreement: stamp {stamp:.0%}, judge {judge:.0%}")
print(f"it catches 70% of them, give or take {margin:.0%}")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("the rubber stamp is turned away", stamp < BAR, True)
check("the real judge gets in", judge >= BAR, True)
check("what it catches is known to within 10 points", margin <= 0.10, True)
