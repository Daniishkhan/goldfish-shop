"""The sums in chapter 24. tools/sums.py runs this, with its own helpers and imports already there."""

letters, hopeless, again = 20_000, 600, 0.38  # a month's letters, those that no draft can fix, and how often the others are refused
write, review = (3_000 * 2 + 400 * 10) / 1e6, (3_000 * 2 + 200 * 10) / 1e6  # at $2 and $10 a million tokens
refused = [hopeless + (letters - hopeless) * again**k for k in range(6)]  # after 0, 1, 2 ... drafts
SUMS[24] = f"A reviewer refuses {pct(refused[1] / letters)} of 20,000 first drafts. By the average, {letters * 0.4**5:.0f} letters are refused five times out of five. But if 600 of them can't be fixed by any draft, it's {refused[5]:.0f}. And if the limit leads to the post, all of those go out."
default = 5_004 * write + 5_003 * review  # 10,007 steps, one for each node
month = sum([letters, *refused[1:5]]) * (write + review)
slips = lambda drafts: 1 - 0.9**drafts  # it misses one bad letter in ten
ALSO[24] = [
    f"{2**11:,} combinations, a twelfth makes it {2**12:,}",
    f"at {(write + review) * 100:.1f} cents a lap",
    f"That's ${default:.0f} for one letter",
    f"goes round for {5_003 * 12 / 3600:.0f} hours",
    f"they'd come to ${rounded(hopeless * default)}",
    f"should cost about ${rounded(month, 1)}",
    f"each of them would have cost {(13 * write + 12 * review) * 100:.0f} cents",
    f"which is about ${hopeless * 3 * (write + review):.0f} a month",
    f"the fifth draft saves {round(refused[4]) - round(refused[5])} letters out of 20,000. The second saves {round(refused[1]) - round(refused[2]):,}",
    f"So {pct(slips(5))} get approved: {hopeless * slips(5):.0f} bad letters a month",
    f"it's {pct(slips(2))}, or {hopeless * slips(2):.0f} letters",
    f"about {rounded(refused[4] - refused[5] + hopeless * 0.9**4 * 0.1)} a month: the {round(refused[4]) - round(refused[5])} that the fifth draft rescues, and {hopeless * 0.9**4 * 0.1:.0f} hopeless ones",
    f"{hopeless * 0.9**5 + refused[5] - hopeless:.0f} are with a person, and {hopeless * slips(5):.0f} of the approvals are wrong",
    f"{letters - round(refused[5]):,} letters went out with an approval",
    f"that's {refused[5] * 10 / 60:.0f} hours a month",
    f"costs about {pct(month / (letters * (write + review)) - 1)} more than a single lap",
    f"Five drafts take {5 * 3 + 2} steps",  # write, facts and policy, five times, and then polish and send
]
