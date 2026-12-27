"""The sums in chapter 11. tools/sums.py runs this, with its own helpers and imports already there."""

speed, thinks, cap, tries = 80, 4_000, 1_600, 3  # tokens a second, and tokens
SUMS[11] = f"4,000 thinking tokens at 80 tokens a second is {thinks / speed:.0f} seconds before the first word of the answer. Limit each call to 20 seconds and try three times, and the customer waits {cap * tries / speed:.0f} seconds, you pay for {cap * tries:,} tokens, and there's no answer."
all_day, few = 40_000, 4_000  # one question in ten is hard
many = all_day - few


def asked(price_in, price_out, thinking):
    """One question in dollars: 6,000 tokens in, and 200 out after the thinking."""
    return (6_000 * price_in + (thinking + 200) * price_out) / 1e6


most = many * asked(2, 10, 4_000) + few * asked(2, 10, 12_000)
one_model = many * asked(2, 10, 100) + few * asked(2, 10, 1_500)
sorting = all_day * (300 * 0.2 + 10 * 1) / 1e6  # the router reads 300 tokens, and writes a word or two
# the router puts 5 in 100 of each kind in the wrong lane
lanes = (many * (0.95 * asked(0.2, 1, 0) + 0.05 * asked(2, 10, 100))
         + few * (0.95 * asked(2, 10, 1_500) + 0.05 * asked(0.2, 1, 0)) + sorting)
needs = [800, 1200, 1800, 2400, 3000, 3800, 4400, 5600, 7000, 10_000]  # sums to 40,000, so 4,000 on average
fits = sum(n + 200 <= cap for n in needs)
cut = few * (10 - fits) // 10
wasted = cut * cap * tries * 10 / 1e6
hard_right = 19 + (60 - 18)  # the slow model on the two easiest in ten, the small one on the rest
missed = few * 5 // 100
fast_lane = many * 95 // 100 + missed
sample = fast_lane // 100
ALSO[11] = [
    f"A day at medium costs ${one_model:,.0f}, or about ${rounded(one_model * 365, 3)} a year",
    f"Most of that is the ${all_day * 6_000 * 2 / 1e6:,.0f} for reading",
    f"At 1,000 a day the whole bill is ${one_model / 40:.0f}, and everything from here on would save about ${rounded((one_model - lanes) * 365 / 40)} a year",
    f"At 300 tokens a question, sorting all 40,000 costs about ${sorting:.0f} a day",
    f"{many * 5 // 100:,} of 36,000 | About a second each, and ${many * 0.05 * (asked(2, 10, 100) - asked(0.2, 1, 0)):.0f} a day",
    f"{missed} of 4,000 | {missed * (80 - 60) // 100} more customers a day",
    f"The eval says {(860 + 85) / 10:.1f}%",
    f"{cut:,} of them go this way. Each pays for {cap * tries:,} tokens that are thrown away. That's ${wasted:.0f} a day, or about ${rounded(wasted * 365)} a year",
    f"of the 100 hard ones, {hard_right} come out right, and not 85. In all that's {(860 + hard_right) / 10:.1f}%",
    f"The limit saved {sum(needs) + 2_000 - sum(n + 200 if n + 200 <= cap else cap * tries for n in needs):,} tokens in {sum(needs) + 2_000:,}",
    f"With the router's mistakes in it, the whole day now costs about ${lanes:.0f}, against ${one_model:.0f} for one model at medium. That's about ${rounded((one_model - lanes) * 365, 3)} a year",
    f"The small model answers {fast_lane:,} questions for ${fast_lane * asked(0.2, 1, 0):.0f}, the big one answers {all_day - fast_lane:,} for ${lanes - sorting - fast_lane * asked(0.2, 1, 0):.0f}, and sorting them is ${sorting:.0f}",
    f"That's {sample} a day",
    f"If they disagree on 5 in 100, that's {sample * 0.05:.0f} a day",
    f"something that's 1 in {rounded(fast_lane / missed)}",
    f"Routing saves {pct(1 - lanes / most)}",
    f"which cost ${rounded(most, 3)} a day",
    f"one model at medium, and it's {pct(1 - lanes / one_model)}",
    f"the whole day costs about ${800 * one_model / all_day:.0f}",
    f"for about {100 * (asked(2, 10, 1_500) - asked(0.2, 1, 0)):.0f} cents each time",
]
