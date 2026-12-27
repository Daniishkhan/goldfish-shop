"""The sums in chapter 28. tools/sums.py runs this, with its own helpers and imports already there."""

steps, decides, orders, note, tries = 50, 46, 47, 31, 8  # the wrong note is made at step 31, and the order goes out at 47
year, month, price = 480, 480 // 12, 900  # pumps, and dollars for one
again, late = tries * steps, tries * (steps - 45)
sent = (1 + tries) * year  # each fork from step 45 orders the wrong number again, if it has a key of its own
SUMS[28] = f"Try 8 more endings to a 50-step run. From the beginning: {again} steps. From the checkpoint after step 45: {late}. But the wrong number was written down at step 31, so all 8 order {year} pumps instead of {month}. If each fork has a key of its own, that's {sent:,} pumps with the first order, at ${price} each: ${sent * price / 1e6:.1f} million."
context = [5_000 + 1_000 * n for n in range(1, steps + 1)]  # tokens that each step reads
lines = 2_400  # order lines a month, for 60 plants
ALSO[28] = [
    f"8 × 50 = {again} steps",
    f"then {pct(1 - 0.99**steps)} of all 50-step runs",
    f"Eight tries are {late} steps",
    f"20 for each try instead of 5, so {tries * (steps - 30)} for eight",
    f"That's {decides - 30} steps for each try",
    f"the {year - month} that aren't needed are ${(year - month) * price:,}",
    f"{sent:,} pumps with the first, and ${sent * price / 1e6:.1f} million",
    f"1 − 0.5⁸, which is {pct(1 - 0.5**tries, 1)}",
    f"It costs {tries * (decides - 30)} steps, up to the order",
    f"does that once in {2**tries}",
    f"slips through {pct(1 - (1 - 0.5**tries) ** tries)} of the time",
    f"it's {lines * 3 // 100} a month. At five minutes each that's {['no', 'one', 'two', 'three', 'four', 'five', 'six'][lines * 3 // 100 * 5 // 60]} hours",
    f"the last five steps read {pct(sum(context[-5:]) / sum(context))} of all the tokens",
    f"That's {lines * steps * 30 / 1e6:.1f} GB a month. I'd keep all of it for 90 days, at about {lines * steps * 30 * 3 / 1e6:.0f} GB",
]
