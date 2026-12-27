"""The sums in chapter 2. tools/sums.py runs this, with its own helpers and imports already there."""

claims, torn, sure_and_wrong = 100_000, 5_000, 1_000
top_right, top_wrong = 3_000, 2_000  # of the torn ones. The likeliest amount has 60%, and it's right in 60% of them
a_reading = (8_000 * 2 + 10 * 10) / 1e6  # at $2 and $10 a million tokens
greedy_wrong = top_wrong + sure_and_wrong
differ = 1 - 0.6**3 - 0.4**3  # three readings that aren't all the same
to_people = torn * differ
still_wrong = top_right * 0.4**3 + top_wrong * 0.6**3 + sure_and_wrong
one_roll = top_right * 0.4 + top_wrong * 0.6 + sure_and_wrong
SUMS[2] = f"100,000 claim files are read three times each, at temperature 0. The second and third readings cost ${2 * claims * a_reading:,.0f}, and they almost never disagree with the first, so {greedy_wrong:,} wrong amounts are marked as checked. With the dice left on, {to_people:,.0f} files go to a person, and {still_wrong:,.0f} wrong amounts are left."
low, high = likely(6, 200)
ALSO[2] = [
    f"{pct(1 - 20 / claims, 2)} of",
    f"only {pct(0.99**100)} of the time",
    f"{pct(1 - 0.995**200)} of 200-token answers",
    f"{a_reading * 100:.2f} cents",
    f"${2 * claims * a_reading:,.0f}",
    f"differ on {pct(differ)} of the torn files",
    f"{to_people:,.0f} files. At two minutes each that's {to_people * 2 / 60:.0f} hours",
    f"{torn:,} files, or {torn * 2 / 60:.0f} hours",
    f"{one_roll:,.0f} wrong amounts",
    f"between {pct(low)} and {pct(high)}",
    f"{still_wrong:,.0f} of the {claims - to_people:,.0f}",
    f"{pct(still_wrong / (claims - to_people), 1)} of them",
    f"{['no', 'one', 'two', 'three'][round(to_people * 2 / 60 / 40)]} weeks for one person",  # at 40 hours a week
]
