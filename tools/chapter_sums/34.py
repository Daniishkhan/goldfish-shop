"""The sums in chapter 34. tools/sums.py runs this, with its own helpers and imports already there."""

asked, answer = 100, 60  # customers a day who are asked for a document, and who send it in time
letters, seconds = 620, 6  # letters an hour, and how long the model takes to read one
takes = letters * seconds / 60  # minutes for one hour's letters
assert 60 < takes <= 120  # so every second run is skipped
a_day, months = letters * 24, 180
unread = a_day // 2
SUMS[34] = f"A job runs every hour, reads the last hour's letters one at a time, and is skipped if the last run is still going. At 580 letters an hour and 6 seconds each, a run takes {580 * seconds // 60} minutes and every letter is read. At {letters} it takes {takes:.0f}, so every second run is skipped, and {unread:,} letters a day are never read."
due, right, wrong = asked * 30, (asked - answer) * 30, answer * 30 // 2
per_deploy = lambda hours: int(84 // hours) + 1  # days counted off between two deploys, 84 hours apart, if a count takes so many hours
late, early = [(29 // per_deploy(h) * 84 + 29 % per_deploy(h) * h) / 24 for h in (24 * (takes + 60) / 60, 24)]  # when the 30th is counted
assert 48 < late < 52
ALSO[34] = [
    f"sent {asked * months:,} requests and not one reminder",
    f"{(asked - answer) * (months - 30):,} of them should have had a reminder",
    f"about {asked * 30:,} waits open at any moment",
    f"{letters / 580 - 1:.0%} more letters",
    f"{a_day:,} letters at {seconds} seconds each are {a_day * seconds / 3600:.1f} hours of reading",
    f"{answer // 2} customers a day",
    f"{right + wrong:,} reminders last month, all of them on time",
    f"{wrong} of them went to people who had already sent the document",
    f"only {right:,} should have gone out",
    f"that's about {rounded(a_day / 50)} letters a day",
    f"{a_day / 50 / 5:.0f} a day, or about an hour of one person's time",
    f"it's {2_000_000 / 50 / 3600:.0f} hours",
    f"{24 * 60 // 70 + 1} runs a day in place of 24",
    f"24 passes take {24 * (takes + 60) / 60:.0f} hours",
    f"after about {late / 7:.0f} weeks".replace("7 weeks", "seven weeks"),
    f"after about {int(early)} days",
    f"{a_day / 5:,.0f} a day, or {rounded(a_day / 5 / 60)} hours".replace("2,976", "about 3,000"),
    f"at 6 seconds each that's {letters * seconds / 60 / 3:.0f} minutes",
]
