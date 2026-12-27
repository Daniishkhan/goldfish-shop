"""The sums in chapter 55. tools/sums.py runs this, with its own helpers and imports already there."""


def loop(rounds: list[float], forgiven: int = 0) -> float:
    """The chance of an offer, if at most this many rounds may end in a no. The rounds don't influence each other."""
    noes = [1.0]  # the chance of 0 noes so far, of 1, and so on
    for p in rounds:
        noes = [a * p + b * (1 - p) for a, b in zip([*noes, 0], [0, *noes])]
    return sum(noes[: forgiven + 1])


SUMS[55] = f"Five rounds, and you'd pass each of them 80% of the time: {pct(loop([0.8] * 5))}, if every round has to be a yes. If the company forgives one weak round, {pct(loop([0.8] * 5, 1))}."
# the example engineer: recruiter, coding, design, hiring manager, values
now, polished, mended = [0.9, 0.9, 0.8, 0.4, 0.9], [0.9, 0.95, 0.8, 0.4, 0.9], [0.9, 0.9, 0.8, 0.7, 0.9]
strong = 0.95
ALSO[55] = [
    f"The average round is {pct(sum(now) / 5)}, and the loop is {pct(loop(now))}",
    f"from {pct(loop(now))} to {pct(loop(polished))}",
    f"to {pct(loop(mended))}",
    f"from {pct(loop(now, 1))} to {pct(loop(polished, 1))}",
    f"to {pct(loop(mended, 1))}",
    f"gets turned down {pct(1 - 0.8**5)} of the time",
    f"still gets turned down {pct(1 - strong**5)} of the time",
    f"The loop goes to {pct(loop([0.9, 1, 0.8, 0.4, 0.9]))} with the coding, and to {pct(loop([0.9, 0.9, 0.8, 0.5, 0.9]))} with the evals",
    f"gets the offer {pct(loop([0.8] * 5, 1))} of the time, and not {pct(loop([0.8] * 5))}",
    f"{pct((1 - 0.8**5) ** 3)} of the time",  # three loops, three times no
    f"{pct((1 - strong**5) ** 3)} of the time",
    f"twice out of twice only {pct(0.2**2)} of the time",
    f"{5 * 2} to {5 * 3} questions about your past",  # five interviewers, two or three each
    f"from {pct(likely(57, 60)[0])} to {pct(likely(57, 60)[1])}",
    f"{6 + 32} postings",
    f"Of the {23 + 15} postings, {38 - 6} say nothing",
]
