"""The sums in chapter 22. tools/sums.py runs this, with its own helpers and imports already there."""

resists, hostile_a_day, days = 0.99, 10, 20  # the wholesaler's own test, and an example of how many come in
today, month = 1 - resists**hostile_a_day, 1 - resists ** (hostile_a_day * days)
SUMS[22] = f"An agent ignores 99 hostile emails in 100. At ten a day, there's a {pct(today)} chance that one works today, and {pct(month)} that one does within a month of {days} working days."
emails, calls, seconds = 500, 6, 20
questions = emails * calls
one, none = likely(99, 100), likely(100, 100)
address = len("https://parcels.example/check?note=") + 10 * len("INV-20418:1250,") - 1
assert address < 200 and 2.5 < emails * seconds / 3600 < 3
ALSO[22] = [
    f"there's a {pct(today)} chance that one works today. Within a month of {days} working days, it's {pct(month)}",
    f"That's {questions:,} questions a day. At {seconds} seconds each it's {questions * seconds / 3600:.0f} hours of clicking",
    f"which leaves {7 * 3600 / questions:.0f} seconds for each",  # one person, seven hours
    f"about 30 a day, and that's {30 * seconds // 60} minutes" if 30 * seconds // 60 != 10 else "about 30 a day, and that's ten minutes",
    f"somewhere between {pct(one[0], 1)} and {pct(one[1], 1)}",
    f"up to {math.ceil(100 * (1 - none[0]))} in 100 still could",
    f"{emails} replies at {seconds} seconds are nearly three hours of clicking a day",
]
