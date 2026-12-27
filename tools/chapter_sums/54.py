"""The sums in chapter 54. tools/sums.py runs this, with its own helpers and imports already there."""


def ticket(price_in: float, price_out: float, cached: int, fresh: int, out: int) -> float:
    """Cents for one ticket. Prices are for a million tokens, and a cached token costs a tenth."""
    return 100 * (cached * price_in * 0.1 + fresh * price_in + out * price_out) / 1e6


JOBS = 1_000_000
big, small = ticket(2, 10, 0, 8_000, 400), ticket(0.2, 1, 0, 4_000, 200)
cached, one_word = ticket(2, 10, 7_000, 1_000, 400), ticket(2, 10, 7_000, 1_000, 10)
assert round(big, 6) == 2 and round(small, 6) == 0.1


def bill(up: float, each: float = big) -> float:
    return JOBS * (small + up * each) / 100


SUMS[54] = f"A million jobs at {big:.0f} cents: ${JOBS * big / 100:,.0f}. Send them all to a small model at a tenth of a cent, and pass on the 10% it can't do: ${bill(0.1):,.0f}."

dull, best = round(JOBS * one_word / 100, -2), bill(0.1, 0.35)  # 0.351 cents, which the text calls 0.35
ALSO[54] = [
    f"| Cached | 0.14¢ | 0.2¢ | 0.4¢ | ${JOBS * cached / 100:,.0f} |",
    f"| Cached, and one word back | 0.14¢ | 0.2¢ | 0.01¢ | ${dull:,.0f} |",
    f"That's {round((0.94 - 0.82) * JOBS):,} more tickets a month in the wrong queue",
    f"At two cents each that's ${20_000 * big / 100:.0f}",
    f"passing up a tenth at that cheaper price, costs ${best:,.0f}. That saves ${12 * (dull - best):,.0f} a year",
    f"At ten times the tickets it's ${120 * (dull - best):,.0f} a year",
    f"which is a factor of {20_000 / best:.0f}",
    f"brings back {100 * (222 - 74):,} fraud reports a month",
    f"That's {100 * 156:,} a month",
    f"That's {700} tickets, or {700 / 60:.0f} hours of reading",
    f"The fraud desk went from about {round(19_700 / 30, -1):.0f} reports a day to {round(7_400 / 30, -1):.0f}",
    f"The filter bought {96.4 - 94.6:.1f} points on the average",
    f"{230 - 152} reports still go astray",
    f"At two cents that's ${JOBS / 100 * big / 100:.0f} a month",
    f"That's ${60_000_000 * 0.35 / 100:,.0f} a month",
    f"The big model was losing {23_000 - 19_700:,} fraud reports a month",
    f"${bill(0):,.0f} for the small one and about ${round(JOBS / 3 * big / 100, -2):,.0f} for the big one: ${round(bill(1 / 3), -2):,.0f}",
    f"when it passes up more than {pct(1 - small / big)}",
]
