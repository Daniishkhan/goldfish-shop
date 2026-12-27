"""The sums in chapter 31. tools/sums.py runs this, with its own helpers and imports already there."""

an_hour, open_for = 475, 12 - 8  # refunds that start each hour, and the hours before the bank's noon
jobs = an_hour * open_for
price, before, after = 80, 10, 15  # dollars, and the return fee in percent
paid, said = price * (100 - before) // 100, price * (100 - after) // 100
SUMS[31] = f"{an_hour} refunds an hour are paid before noon, so {jobs:,} jobs wait for the bank's report. After one restart they all stop, and they start again by themselves at midnight. Later a return fee goes from {before}% to {after}% while jobs wait, and there's no error: {jobs:,} letters say ${said} where ${paid} was paid, and the books are ${jobs * (paid - said):,} out."
tries = (24 - 18) * 6  # one every ten minutes, from 18:00 to midnight
ALSO[31] = [
    f"if the average order is ${price}, the books say ${jobs * said:,} at the end of the day and the bank says ${jobs * paid:,}. That's ${jobs * (paid - said):,} apart",
    f"The bank paid ${paid}, and the customer has a letter that says ${said}",
    f"98% of the time, a job with 30 decisions replays without a difference only {pct(0.98 ** 30)} of the time",
    f"If each decision is a coin flip, eight of them are enough to bring it down to once in {2 ** 8}",
    f"If one letter in 50 gets that far, that's {jobs // 50} a day. At three minutes each it's about {['', '', 'two'][round(jobs // 50 * 3 / 60)]} hours",
    f"For {jobs:,} jobs over six hours that's around {jobs * tries:,} useless replays",
]
