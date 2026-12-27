"""The sums in chapter 15. tools/sums.py runs this, with its own helpers and imports already there."""

asked = 90_000  # refund requests a month
above = asked * 4 // 100  # for more than $200, and $480 on average
split = above // 4  # the agent sends them in pieces. One in four is an assumption
pieces = math.ceil(480 / 200)
SUMS[15] = f"An agent may refund $200 without a person. Of 90,000 requests a month, 4% are for more, at $480 on average. The error says that $200 is the most, so one time in four (an assumption) the agent sends the refund in pieces: {split * pieces:,} calls, every one of them allowed, and ${split * 480:,} that no person approved."
long_list = 1_900 * 90  # orders, and tokens for each
ALSO[15] = [
    f"That's {above:,}, at $480 on average",
    f"that's {split} refunds in {split * pieces:,} calls",
    f"together they come to ${split * 480:,}",
    f"paid out ${split * 480:,} in refunds above its limit",
    f"all four come out right {pct(0.97**4)} of the time",
    f"it's {long_list:,} tokens, or ${long_list * 2 / 1e6:.2f} at $2 a million",
    f"{above * 5 // 60} hours a month, so two people",  # at 150 hours each
    f"this query would have listed {split // 30} orders",
    f"it would have had {split // 30} lines, or ${split // 30 * 480:,}",
    f"would get ${480 + 200}",
]
