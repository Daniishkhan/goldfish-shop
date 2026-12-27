"""The sums in chapter 18. tools/sums.py runs this, with its own helpers and imports already there."""


def long_run(reports=300, log=15_000, files=False, clear=False, trigger=150_000, start=8_000):
    """One conversation, four steps for each report. The first step reads a log, and the others bring back 1,000 tokens.

    Each step the model writes 300. A summary is 1,500, and the last three steps are kept as they are.
    Cleared results go 20 at a time, and leave 30 tokens each. Prices: $2 and $10 a million, reads 0.1, writes 1.25.
    """
    words, history, base, cached = 300, [], start, 0
    summaries, first, cost, sent = 0, None, 0.0, 0
    for step in range(1, reports * 4 + 1):
        if clear and sum(r > 30 for r in history[:-3]) >= 20:
            still = next(i for i, r in enumerate(history) if r > 30)  # the cache is good up to here
            cached = min(cached, base + sum(history[:still]) + words * still)
            history = [min(r, 30) for r in history[:-3]] + history[-3:]
        size = base + sum(history) + words * len(history)
        if size > trigger:
            cost += (cached * 0.1 + (size - cached) * 1.25) * 2e-6 + 1_500 * 10e-6  # the call that writes the summary
            sent += size
            summaries, first, history = summaries + 1, first or step, history[-3:]
            base, cached = start + 1_500, start
            size = base + sum(history) + words * len(history)
        cost += (cached * 0.1 + (size - cached) * 1.25) * 2e-6 + words * 10e-6
        sent, cached = sent + size, size
        result = log if step % 4 == 1 else 1_000
        history.append(200 if files and result > 2_000 else result)
    return summaries, first, cost, sent


runs = [long_run(), long_run(files=True), long_run(files=True, clear=True)]
kept = [0.8 ** r[0] for r in runs]  # a summary keeps a given rule four times out of five
SUMS[18] = f"300 reports, four steps each, in one conversation that's summarised at 150,000 tokens. With the logs in it, that's {runs[0][0]} summaries. With the logs in files it's {runs[1][0]}, and with old results cleared as well, {runs[2][0]}. If a summary keeps a rule four times out of five, the rule is still there at the end {pct(kept[0], 2)}, {pct(kept[1])} or {pct(kept[2])} of the time."
low = long_run(files=True, clear=True, trigger=60_000)
fresh = 0.0  # a conversation for each report: the 8,000 at the start come from the cache
size = cached = 8_000
for result in (200, 1_000, 1_000, 1_000):
    fresh += (cached * 0.1 + (size - cached) * 1.25) * 2e-6 + 300 * 10e-6
    size, cached = size + 300 + result, size
ALSO[18] = [
    f"for {runs[0][1] - 1} steps it does",
    f"| Only summarises | {runs[0][0]} | {pct(kept[0], 2)} | ${runs[0][2]:.0f} |",
    f"| And puts logs in files | {runs[1][0]} | {pct(kept[1])} | ${runs[1][2]:.0f} |",
    f"| And clears old results | {runs[2][0]} | {pct(kept[2])} | ${runs[2][2]:.0f} |",
    f"The whole job costs ${300 * fresh:.0f}, and not ${runs[2][2]:.0f}",
    f"from {100 * runs[2][2] / 300:.0f} cents to {100 * low[2] / 300:.0f}",
    f"It was {runs[2][0]} and it's {low[0]}, and without pins the chance that a rule lasts to the end has gone from {pct(kept[2])} to {pct(0.8 ** low[0])}",
    f"about {200 + 3 * 1_000 + 4 * 300:,} tokens behind, and not {15_000 + 3 * 1_000 + 4 * 300:,}",
    f"1,200 steps are {1_200 * 330:,} tokens",
    f"seen that {100 * (1 - 0.8 ** 20):.0f} times out of 100",
    f"For that you need {math.ceil(math.log(0.05) / math.log(0.98))}",
    f"for {pct(1 - 21 / 1_200)} of the run",
    f"a step adds {(15_000 + 3 * 1_000 + 4 * 300) // 4:,} tokens on average",
]
