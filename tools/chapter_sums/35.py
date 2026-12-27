"""The sums in chapter 35. tools/sums.py runs this, with its own helpers and imports already there."""

open_for, change_every, a_day = 12, 4 * 60, 2_000  # minutes, minutes, approvals. Changes come at random
changed = 1 - math.exp(-open_for / change_every)
SUMS[35] = f"A supervisor has a case open for {open_for} minutes before saying yes, and a waiting case changes once every four hours on average. Then {pct(changed, 1)} of the yeses are for something else than what was read. At {a_day:,} approvals a day, that's {a_day * changed:.0f}, every day."
low, high = likely(5, 20)
ALSO[35] = [
    f"that's {3 * 86_400 // 5:,} requests to hear one word",
    f"the bank pays ${31 * 60:,}",
    f"changes under {pct(changed, 1)} of them. That's {a_day * changed:.0f} approvals a day",
    f"or {pct(1 - changed, 1)}.",
    f"it's full after {2_000 // 5} days",
    f"{a_day * 3 // 60} hours a day, which is {math.ceil(a_day * 3 / 60 / 7)} people at seven hours each",
    f"That leaves {a_day // 5} a day, or {a_day // 5 * 3 // 60} hours: {['', '', '', 'three'][math.ceil(a_day / 5 * 3 / 60 / 7)]} people",
    f"probably somewhere between {pct(low)} and {pct(high)}",
    f"{50_000 // 10:,} questions a second",
    f"refuses {pct(1 - math.exp(-12 / 10))} of the answers",
]
