"""The sums in chapter 17. tools/sums.py runs this, with its own helpers and imports already there."""

steps, front, more = 40, 20_000, 1_000  # requests in a run, tokens of rules and tools, tokens that each step adds
inputs = [front + more * n for n in range(steps)]
total, new = sum(inputs), inputs[-1]  # all that's sent, and all that's sent for the first time
again = total - new
plain, still17, moved17 = total * 2 / 1e6, (again * 0.2 + new * 2.5) / 1e6, total * 2.5 / 1e6
SUMS[17] = f"An agent takes 40 steps, with 20,000 tokens to begin with and 1,000 more at each step. The input costs ${still17:.2f} a run when the prefix stays still, and ${moved17:.2f} with the time on line 1. With no cache at all it would be ${plain:.2f} (at $2 a million, with cache reads at 0.1 of the price and writes at 1.25)."
runs, slow = 500, 50  # a day, and how many of them go through the worker that still writes the time
fast_bill, slow_bill = (runs - slow) * still17, slow * moved17
edit = (front + more * 20) * (2.5 - 0.2) / 1e6 - more * (2.5 - 0.2) / 1e6  # the front is rewritten once, at step 21
other = (inputs[20] * 1.25 * 1 / 1e6, (inputs[19] * 0.2 + more * 2.5) / 1e6)  # one step on a model at $1, from cold, and staying at $2
low17, high17 = 0.96, 0.90
def rate17(h): return h * 0.1 + (1 - h) * 1.25
ALSO[17] = [
    f"{total / 1e6:.2f} million tokens",
    f"only {new:,} of them are new",
    f"${(moved17 - still17) * runs:,.0f} a day",
    f"{pct(again / total)} of the input",
    f"about {rounded(edit * 100, 1)} cents",
    f"{pct(edit / still17)} more for the run",
    f"${still17 + edit:.2f}",
    f"{pct((runs - slow) / runs * again / total)}. That sounds healthy",
    f"{pct(slow_bill / (slow_bill + fast_bill))} of the input bill",
    f"${fast_bill + slow_bill:,.0f} a day, and it should be ${runs * still17:,.0f}",
    f"{pct(rate17(high17) / rate17(low17) - 1)} more",
    f"{new * 2.5 / 1e6 * 100:.0f} cents",
    f"{other[0] * 100:.1f} cents",
    f"{other[1] * 100:.1f} cents",
    f"{total * runs / 1e6:.0f} million input tokens a day",
    f"{new * runs / 1e6:.1f} million",
    f"{500 * 12 * 3 // 100} answers a day",
    f"{500 * 12 * 3 // 100 * 2 // 60} hours a day",
    f"about {rounded(slow * 12 * 3 / 365, 1)} contracts a day",  # one run in ten waits three days, 12 contracts in each
    f"${2000 * 9_910 * 2.5 / 1e6:.0f}",
]
