"""The sums in chapter 57. tools/sums.py runs this, with its own helpers and imports already there."""

# The document assistant: 20,000 questions a day, 3,000 of them from contractors
stale = 1_000 * 4 // 100
SUMS[57] = f"Contractors ask 1,000 questions a day about work instructions, and 4% of those are about one whose newest revision they can't open. That's {stale} answers a day from a withdrawn document, and {stale * 65:,} in a quarter of 65 working days."

# The support assistant: kind -> answered by itself in a day, and how many of those are wrong
day = {"where is it": (1_600, 10), "change the delivery": (700, 7), "prices and rules": (500, 8), "customs and duty": (200, 35)}
answered, wrong = (sum(n) for n in zip(*day.values()))
assert (answered, wrong) == (3_000, 60)
assert 1 - likely(299, 300)[0] < 0.02  # one wrong in 300
person = 6 / 60 * 30  # six minutes, at $30 an hour
repair = 15 / 60 * 30
call4 = 4 * (5_000 * 2 + 200 * 10) / 1e6  # four calls to the model
bill = 5_000 * 0.05 + 2_000 * person + 60 * repair
closed = 5_000 * 0.05 + 2_200 * person + 25 * repair

# Documents
ask_once = (8_500 * 2 + 300 * 10) / 1e6
page = (1_568 * 2 + 600 * 10) / 1e6
scans = 40_000_000 * page
passages = 160_000_000
ALSO[57] = [
    f"{wrong} wrong answers a day",
    f"{35 / wrong:.0%} of the wrong ones",
    f"{35 / 200:.1%}",
    f"it answers {answered - 200:,} a day and gets {wrong - 35} of them wrong",
    f"about {round(call4 * 100)} cents",
    f"${5_000 * 0.05:.0f} a day for the model",
    f"${2_000 * person:,.0f} for people",
    f"${60 * repair:.0f} for the wrong ones",
    f"${bill:,.0f} a day",
    f"${bill / (5_000 - 60):.2f} for each question that comes out right",
    f"${5_000 * person:,.0f} a day",
    f"for ${200 * person:.0f}, and saves ${math.floor(35 * repair)} of putting things right",
    f"as high as {1 - likely(297, 300)[0]:.1%}",
    f"about ${(closed - bill) / 35:.0f} for each wrong answer",
    f"{2_000 * 6 / 60 / 6:.0f} people",
    f"${2_000 / 60 * 30:,.0f} a day, which is four times",
    f"95% sure that fewer than {1 - 0.05 ** (1 / 300):.0%} are",
    f"{600 / 60 * 5:.0f} conversations at once",
    f"{4_000 * 12 / 3600:.0f} at once",
    f"{4_000 * 8_500 / 60 / 1e3:.0f},000 tokens a minute",
    f"{0.99**50:.0%} of the time",
    f"{ask_once * 100:.0f} cents",
    f"${20_000 * ask_once:.0f} a day",
    f"${20_000 * ask_once * 250 / 1000:.0f},000 a year",
    f"${rounded(scans, 3)}",
    f"${rounded(scans / 2, 2)}",
    f"{passages * 1_024 * 4 / 1e9:.0f} GB",
    f"{300_000 * 16 * 1_024 * 4 / 1e9:.0f} GB",
    f"{400 * 5 / 60:.0f} hours a day",
    f"${rounded(400 * 5 / 60 * 50)} a day",
    f"about {4_000 * 8 / 3600:.0f} a second",
    f"about ${rounded(1_200_000 * page)}, or half that by batch",  # the first 300,000 documents
    f"${10_000_000 * 12 * 600 * 0.02 / 1e6:,.0f}",
]
