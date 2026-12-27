"""The sums in chapter 44. tools/sums.py runs this, with its own helpers and imports already there."""

# One hour of refund requests. The first model sends 20% to a person, the backup 2%, and people turn down 40% of what they see
requests, usual, generous, hedge = 3_000, 0.20, 0.02, 0.05
bad_hour, ordinary = requests * (usual - generous), requests * hedge * (usual - generous)
wrong, month = bad_hour * 0.40, ordinary * 10 * 30  # ten busy hours a day
SUMS[44] = f"The first model sends 20% of 3,000 refund requests an hour to a person, and the backup sends 2%. A bad hour on the backup lets {bad_hour:.0f} through that a person should have seen. Hedge 5% of the calls to it, and that's {ordinary:.0f} in every ordinary hour, or {month:,.0f} in a month of ten-hour days."
calls_cost = requests * (3_000 * 2 + 200 * 10) / 1e6
rare = sum(math.comb(100, k) * usual**k * (1 - usual) ** (100 - k) for k in range(7))
teams = [500, 150, 250, 700, 400]  # thousand tokens a minute
assert sum(teams) == 2_000
card = 2_000 * 3600 / 1e6  # million tokens an hour, when it's full
ALSO[44] = [
    f"The other {bad_hour:.0f} were approved without one",
    f"that's {wrong:.0f} refunds at $75 on average: ${wrong * 75:,.0f}. The model calls for that hour cost ${calls_cost:.0f}",
    f"That's {requests * hedge:.0f} answers an hour from the model that's never in doubt, and {ordinary:.0f} refunds that no person sees",
    "In twenty ordinary hours" if round(bad_hour / ordinary) == 20 else "?",
    f"it's {month:,.0f} in a month",
    f"By then {100 * (usual - generous):.0f} refunds had slipped through",
    f"about once in {round(1 / (300 * rare), -1):.0f} days",  # 300 lots of 100 a day
    f"All together, {100 * (usual * (1 - hedge) + generous * hedge):.0f} in 100 went to a person",
    f"An ordinary hour sends them {requests * usual:.0f} requests. At two minutes each that's {requests * usual * 2 / 60:.0f} people",
    f"that's {requests * 2 / 60:.0f} people, at two in the afternoon",
    f"60,000 tokens cost {60_000 * 2 / 1e6 * 100:.0f} cents. From a warm cache it's a tenth of that, {60_000 * 0.2 / 1e6 * 100:.1f} cents, and writing them into a new cache costs a quarter more, {60_000 * 2.5 / 1e6 * 100:.0f}",
    "is nine more refunds" if round(requests / 60 * (usual - generous)) == 9 else "?",
    f"about once in {round((1 - 0.4**5) / (0.6 * 0.4**5), -1):.0f} calls",
    "The other 88 went to look" if 101 - 13 == 88 else "?",
    "only a quarter of the traffic has to move" if teams[0] / sum(teams) == 0.25 else "?",
    f"That's {4 / card * 100:.0f} cents for a million tokens. If it's busy a tenth of the time, it's ${40 / card:.2f}",
    f"is down for {0.005 * 720:.1f} hours a month",
    "down together for one minute" if round(0.005**2 * 720 * 60) == 1 else "?",
    f"and that's {0.001 * 720 * 60:.0f} minutes",
    f"That's {3**3} calls for one question",
]
