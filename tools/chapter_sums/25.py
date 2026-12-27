"""The sums in chapter 25. tools/sums.py runs this, with its own helpers and imports already there."""

late, works = 1 / 20, 0.95**20  # one check in twenty hangs, and a report has twenty checks
step_lost = (1 - works) ** 3
SUMS[25] = f"Each of 20 checks hangs one time in twenty, so {pct(1 - works)} of the time at least one of them does. If one failure fails the whole step, and the step gets three tries, {pct(step_lost)} of the reports are lost. If each check gets the three tries instead, it's 1 report in {1 / (1 - (1 - late**3) ** 20):.0f}."
each = (40_000 * 2 + 2_000 * 10) / 1e6  # dollars, at $2 and $10 a million tokens
tries = 1 + (1 - works) + (1 - works) ** 2  # of the whole step, on average
good = 20 - 20 * late / (1 - works)  # checks that worked, in a try that failed
fast, slow = 30, 240  # seconds
average = fast * works + slow * (1 - works)
timeouts = 200 * 20 // 20  # a day
assert round(each * 100) == 10 and 1 / 401 < 1 - (1 - late**3) ** 20 < 1 / 399
ALSO[25] = [
    f"Each of those has paid for {3 * 20} checks, and about {3 * good:.0f} of them had worked",
    f"On average that's {math.ceil(fast * 0.95 + slow * 0.05)} seconds",
    f"an average report takes {average // 60:.0f} minutes and {average % 60:.0f} seconds",
    f"happens {pct(works)} of the time. So {pct(1 - works)} of first tries fail",
    f"that's {each * 100:.0f} cents, or ${20 * each:.0f} for a report",
    f"it's ${20 * each * tries:.2f} on average, and a report that's lost has cost ${3 * 20 * each:.0f}",
    f"This team makes 200 a day, so {200 * step_lost:.0f} of them are lost each day",
    f"about {good:.0f} checks out of 20 worked each time",
    f"the bill is about ${20 * each * (1 + late + late**2):.1f}0",
    f"so {pct(1 - 0.98**20)} of the reports have at least one wrong finding",
    f"200 reports a day are {200 * 20:,} checks",
    f"that's {timeouts} a day, and at 10 minutes each it's {timeouts * 10 // 60} hours of work: {rounded(timeouts * 10 / 60 / 8, 1)} people".replace(" 4 people", " four people"),
    f"With three tries it's one check every {['', 'day', 'two days'][round(1 / (4_000 * late**3))]}",
    f"that's {100 * 20:,} checks and {100 * 20 * 40_000 // 10**6} million tokens",
    f"one check in {1 / late**3:,.0f} has no answer. That's one report in 400 for 20 suppliers, and one in {1 / (1 - (1 - late**3) ** 200):.0f} for 200",
    f"All ten work {pct(0.9**10)} of the time (0.9 ten times over). So a try fails {pct(1 - 0.9**10)} of the time, and three in a row fail {pct((1 - 0.9**10) ** 3)} of the time",
]
twice, thrice = (1 - late**2) ** 20, (1 - late**3) ** 20  # no check needs a third try, and none fails all three
now = 30 * works + 90 * (twice - works) + 150 * (thrice - twice) + 180 * (1 - thrice)  # a minute's limit, and then half a minute
assert 60 < now < 75
ALSO[25] += [f"{pct(1 - works)} of the reports still wait for a second try", f"If one supplier hangs all three times, it says \"{3 * 19} suppliers checked\""]
