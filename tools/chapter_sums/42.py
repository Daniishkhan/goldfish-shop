"""The sums in chapter 42. tools/sums.py runs this, with its own helpers and imports already there."""

runs, hours, gap, slow = 400, 2, 2.5, 0.050  # runs a week, hours each, seconds between events, seconds that a question takes longer to save
each_run, share = hours * 3600 / gap, 1 - math.exp(-slow / gap)  # the chance that another helper gets a number and commits in that time
events, lost = runs * each_run, runs * share
SUMS[42] = f"In each run an event is saved every {gap} seconds, and saving a question takes {slow * 1000:.0f} milliseconds longer. So {pct(share)} of the questions are overtaken and never seen: {lost:.0f} a week out of {runs}. Of all {events:,.0f} events that's {pct(lost / events, 4)}, so the dashboard says {math.floor(100_000 * (1 - lost / events)) / 1000}%."
ALSO[42] = [
    f"{pct(1 - 0.99**120)} of two-hour runs lose their viewer at least once",
    f"A run of two hours has {each_run:,.0f} events",
    f"A week of runs is {events / 1e6:.2f} million rows",
    f"so {runs * hours // 50} of them are running at a time",  # in a working week of 50 hours
    f"that's {runs * hours // 50 * 2} tiny queries a second",
    f"{slow * 1000:.0f} in {gap * 1000:,.0f} is {pct(slow / gap)}",
    f"{lost:.0f} out of {events:,.0f} events is {pct(lost / events, 4)}".replace(f"{lost:.0f} out", "Eight out"),
    f"{runs} asked, {runs - lost:.0f} answered",
    f"the oldest event that's left is {each_run - 2000 + 1:.0f}",
    f"That's {runs // 20} a week, at 15 minutes each, or {('zero one two three four five six').split()[runs // 20 * 15 // 60]} hours",
    f"Next month there are {runs * 4:,} runs",
]
