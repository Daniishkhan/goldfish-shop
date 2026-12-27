"""The sums in chapter 5. tools/sums.py runs this, with its own helpers and imports already there."""

orders = 400_000  # a month
undated = orders * 4 // 100  # the email doesn't name a delivery date
invents = 0.8  # each time it's told "that isn't a date", the model makes one up. An assumption
made_up, left = undated * (1 - (1 - invents) ** 2), undated * (1 - invents) ** 2  # two more calls at most
SUMS[5] = f"Of 400,000 orders a month, 4% don't name a delivery date. The door refuses them and asks the model again, twice at most, and each time it makes up a date 80% of the time (an assumption). So the error rate falls from 4% to {pct(left / orders, 2)}, and {made_up:,.0f} orders have a date that no customer gave."
first_call = (1_000 * 2 + 200 * 10) / 1e6  # an email and the prompt, and a short answer, at $2 and $10 a million tokens
again, calls = (1_500 * 2 + 200 * 10) / 1e6, undated + undated * (1 - invents)
silent = undated // 4  # customers who don't answer the automatic question
ALSO[5] = [
    f"That's {undated:,} orders",
    f"{undated * invents:,.0f} made-up dates",
    f"another {undated * (1 - invents) * invents:,.0f}",
    f"The last {left:,.0f} go to a person",
    f"fallen from 4% to {pct(left / orders, 2)}",
    f"{calls:,.0f} extra calls",
    f"That's ${calls * again:,.0f} for {made_up:,.0f} dates",
    f"it's {rounded(undated * 2 / 60, 3)} hours a month",
    f"{silent:,} orders for a person, or {rounded(silent * 2 / 60, 3)} hours",
    f"about ${orders * first_call:,.0f} a month",
    f"{rounded(orders * 5 / 3600, 2)} hours of calls",
    f"about {orders * 5 / (22 * 10 * 3600):.1f} calls at any one time",
    f"about {orders * 5e-6:.1f} seconds for a month of orders",
    f"about {2e9 * 5e-6 / 3600:.1f} hours",
]
