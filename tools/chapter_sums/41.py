"""The sums in chapter 41. tools/sums.py runs this, with its own helpers and imports already there."""

limit, contract, question, contracts = 1_000_000, 40_000, 2_000, 1_000  # tokens a minute, tokens, tokens, how many
a_minute = limit // contract  # contracts that go out in a minute
calling = a_minute * 20 / 60  # a contract's call takes 20 seconds, so this many are open at once
workers = 500
held = workers - calling  # workers with a contract in their hands, waiting for the limit
SUMS[41] = f"The limit lets {a_minute} contracts a minute through. {workers} workers take jobs in turns, so a new customer's question is next out of the queue, and then it waits behind about {rounded(held)} contracts that other workers already hold: {held / a_minute:.0f} minutes."
both = contract + question
ALSO[41] = [
    f"{a_minute} contracts a minute",
    f"{contracts // a_minute} minutes for all of them",
    f"The other {contracts - a_minute} are refused",
    f"{limit / (question + 4_000):.0f} questions a minute instead of {limit / (question + 300):.0f}",
    f"{10 * limit // 10**6} million tokens a minute",
    f"{question / both * 100:.0f}% of the tokens",
    f"only about {calling:.0f} calls are open",
    f"behind about {rounded(held)} other workers",
    f"{limit // question} questions a minute, at 6 seconds each, is {limit // question * 6 // 60} workers",
    f"{(50 - calling) * contract / limit * 60:.0f} seconds",
    f"costs ${contracts * (contract * 2 + 500 * 10) / 1e6:.0f}, or ${contracts * (contract * 2 + 500 * 10) / 1e6 / 2:.2f} by batch",
    f"{pct(1 - 300 / 10_000)} of the day's questions",
    f"That's {pct(60 / 200)} of the customers",
    f"{(1_200_000 - limit) * 8 * 60 // 10**6} million tokens",
    f"{(1_200_000 - limit) * 8 * 60 // limit} minutes behind",
    f"With 200 firms, each gets {limit // 200:,} tokens a minute",
]
