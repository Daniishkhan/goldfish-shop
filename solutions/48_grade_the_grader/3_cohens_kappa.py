# Exercise 48.3: Cohen's kappa
#
# Write `cohens_kappa(expert, judge)` taking two lists of booleans of equal length, and
# `judge_passes(expert, judge, min_kappa=0.6)` returning `True` only when
# `cohens_kappa(expert, judge) >= min_kappa`. Round the returned kappa to 4 decimal
# places. If chance agreement is `1.0`, return `1.0`.


def cohens_kappa(expert: list[bool], judge: list[bool]) -> float:
    n = len(expert)
    p_o = sum(e == j for e, j in zip(expert, judge)) / n
    p_exp = sum(expert) / n
    p_jdg = sum(judge) / n
    p_e = p_exp * p_jdg + (1 - p_exp) * (1 - p_jdg)
    if p_e == 1.0:
        return 1.0
    return round((p_o - p_e) / (1 - p_e), 4)


def judge_passes(expert: list[bool], judge: list[bool], min_kappa: float = 0.6) -> bool:
    return cohens_kappa(expert, judge) >= min_kappa


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


expert = [True] * 90 + [False] * 10
rubber_stamp = [True] * 100
good_judge = [True] * 86 + [False] * 4 + [True] * 2 + [False] * 8
inverted = [not e for e in expert]

check("rubber stamp has kappa 0.0", cohens_kappa(expert, rubber_stamp), 0.0)
check("rubber stamp rejected", judge_passes(expert, rubber_stamp), False)
check("calibrated judge kappa", cohens_kappa(expert, good_judge), 0.6939)
check("calibrated judge accepted", judge_passes(expert, good_judge), True)
check("inverted judge rejected", cohens_kappa(expert, inverted) < 0, True)
