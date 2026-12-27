"""The sums in chapter 53. tools/sums.py runs this, with its own helpers and imports already there."""

quotes_a_day, remembered = 3_000, 0.60 * 0.30  # 60% are about trained parts, and 30% of prices went up
at_risk = quotes_a_day * remembered
wrong_price = at_risk * 0.5  # it goes by memory half the time, like the chapter's toy after 300 rounds
lost_a_day = wrong_price / 3 * 40  # a third are accepted, at $40 too little
SUMS[53] = f"A model that writes 3,000 quotes a day was trained on old quotes about the best-selling parts, which get 60% of the questions. Then 30% of prices go up. That's {at_risk:.0f} quotes a day where it remembers an old price. If it goes by memory in half of them, {wrong_price:.0f} are wrong, with the right price in the prompt each time. If a third are accepted, at $40 too little, that's ${lost_a_day:,.0f} a day, and ${lost_a_day * 15:,.0f} in 15 working days."

square, thin = 4096**2, 2 * 4096 * 8
adapter = thin * 2 * 32 * 2  # bytes: two squares in each of 32 layers, 2 bytes a number
trained_tokens = 4_000 * 2_700 * 3
ALSO[53] = [
    f"{60_000 * 30 / 1e6:.1f} million tokens, or ${60_000 * 30 * 2 / 1e6:.2f} a question",
    f"It's ${1_900 * quotes_a_day * 2 / 1e6:.2f} a day",
    f"it's about ${1_900 * quotes_a_day * 0.2 / 1e6:.2f}",
    f"which is {quotes_a_day * 12 // 100} a day",
    f"That's {200 * 16 / 1000:.1f} TB",
    f"{square / 1e6:.1f} million numbers. Its two thin ones, 8 wide, are {thin:,}: {pct(thin / square, 1)} of that",
    f"the whole add-on is {adapter / 1e6:.1f} MB, and the 200 branches take {200 * adapter / 1e9:.1f} GB",
    f"{at_risk:.0f} are about a part whose old price",
    f"That's {wrong_price:.0f} wrong quotes a day",
    f"that would still be {at_risk / 20:.0f} wrong quotes a day",
    f"That's ${lost_a_day:,.0f} a day",
    f"${lost_a_day * 15:,.0f}",
    f"even 300 questions have a {pct(0.99**300)} chance of all passing",
    f"from almost none to {pct(wrong_price / quotes_a_day)}",
    f"{wrong_price:.0f} a day at two minutes each is nine hours",  # 540 minutes
    f"are {trained_tokens / 1e6:.0f} million tokens",
    f"so that's ${trained_tokens * 1.05 / 1e6:.0f}",  # $1.05 a million, Together's list price on 27 December 2026
    f"at a minute each is {4_000 / 60:.0f} hours",
    f"200 out, come to ${quotes_a_day * 30 * (2_500 * 2 + 200 * 10) / 1e6:.0f} a month",  # 2,500 tokens in, 200 out
    f"at $4 an hour that's ${4 * 24 * 30:,}",
]
assert wrong_price * 2 / 60 == 9
