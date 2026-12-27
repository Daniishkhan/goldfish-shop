"""The sums in chapter 26. tools/sums.py runs this, with its own helpers and imports already there."""


def paid_for(steps, crash):  # on average, if every crash starts the job again
    return ((1 - crash) ** -steps - 1) / crash


again, kept = paid_for(100, 0.02), 100 * paid_for(1, 0.02)  # 2% of steps are cut off, and a crash costs that step too
SUMS[26] = f"A 100-step job, with a 2% chance of a crash at each step: {again:.0f} steps paid for on average if every crash means starting again, {kept:.0f} with a checkpoint after each."
step = (30_000 * 2 + 500 * 10) / 1e6  # at $2 and $10 a million tokens
sizes = [0.2 * min(n, 60) for n in range(1, 101)]  # MB: 60 filings of 200 KB, one to a step, and then 40 steps more
gap = 1 - 0.99**60  # a report has at least one of its 60 filings missing, if one in 100 can't be opened
ALSO[26] = [
    f"that's {step * 100:.1f} cents. So a run is ${100 * step:.2f} and a night is ${40 * 100 * step:.0f}",
    f"throws away ${40 * 60 * step:.0f} and three hours",  # 60 steps of 3 minutes
    f"pays for {paid_for(10, 0.02):.0f} steps on average",
    f"A 100-step job pays for {again:.0f}",
    f"it pays for {kept:.0f}",
    f"a checkpoint is {sizes[-1]:.0f} MB",
    f"{sum(sizes):.0f} MB for one run and {40 * sum(sizes) / 1000:.0f} GB for a night",
    f"for 40 runs that's {40 * sizes[-1]:.0f} MB in place of {40 * sum(sizes) / 1000:.0f} GB",
    f"About {40 * gap:.0f}. With 60 filings each, {pct(gap)} of the reports have at least one gap",
    f"{40 * 60 // 100} of them a night, at two minutes each, is {40 * 60 // 100 * 2} minutes",
    f"about {'nine' if round(paid_for(8, 0.02)) == 9 else '?'} steps in place of eight",
]
assert round(40 * gap) * 10 == 180  # three hours
assert 170 < math.sqrt(2 * 2 * 3 * 60 / 0.02) < 200  # every three minutes: a save takes 2 seconds, a crash every 150 minutes
