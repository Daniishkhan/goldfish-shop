"""The sums in chapter 8. tools/sums.py runs this, with its own helpers and imports already there."""

requests, owed, missed, price, days = 2000, 600, 120, 310, 42  # a day, a day, a day, dollars, six weeks
SUMS[8] = f"The test has 40 real cases, all from a list of refunds that were paid by mistake, so a program that says no to everything scores 40 out of 40 as well. The prompt wrongly refuses {missed} passengers a day. After six weeks that's {missed * days:,} of them, and at ${price} each the airline owes ${missed * days * price:,}."
call = (2000 * 2 + 100 * 10) / 1e6  # at $2 and $10 a million tokens
long_call = (15_000 * 2 + 100 * 10) / 1e6  # 900 lines are about 15,000 tokens
low, _ = likely(40, 40)
ALSO[8] = [
    f"describe {2**5} different agents",
    f"are ${60_000 * 10 * 150 * 2 / 1e6:.0f} at $2 a million tokens",
    f"There are {missed * days:,} of them",
    f"the airline owes them ${missed * days * price:,}",
    f"gave away ${112 * price:,} a day, and the new one kept back ${missed * price:,}",
    f"it fell from {pct((owed + 112) / requests)} to {pct((owed - missed) / requests)}",  # everyone who's owed money and 112 who aren't, and then without both
    f"That's {pct(missed / requests)}",
    f"0.94 to the power of 40, which is {pct(0.94**40)}",
    f"they'd have caught it {pct(1 - 0.94**40)} of the time",
    f"40 cases miss it {pct(0.999**40)} of the time",
    f"the prompt has 36 of 40, and {pct(36 / 40)}",
    f"is {6 * 40 * 5:,} calls, and with 2,000 tokens in and 100 out, that's ${6 * 40 * 5 * call:.0f}",
    f"That's {requests * 5 // 100} a day. At four minutes each it's {requests * 0.05 * 4 / 60:.1f} hours",
    f"more than about {pct(low)} of the time",
    f"138 of {200 * (requests - owed) // requests} right where the answer was no, and {200 * owed // requests - 200 * missed // requests} of {200 * owed // requests}",
    f"All {200 * missed // requests} were cancelled flights",
    f"that's {900 * 100 * 3:,} calls. At about 15,000 tokens each it's around ${rounded(900 * 300 * long_call)}",
    f"that's {30 * 100 * 3:,} calls, or about ${rounded(30 * 300 * long_call)}",
]
