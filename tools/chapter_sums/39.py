"""The sums in chapter 39. tools/sums.py runs this, with its own helpers and imports already there."""

long_files = 2_000_000 * 2 // 100
long_read, short_read = (70_000 * 2 + 1_000 * 10) / 1e6, (8_000 * 2 + 500 * 10) / 1e6  # at $2 and $10 a million tokens
wasted, useful = long_files * 3 * long_read, (2_000_000 - long_files) * short_read
SUMS[39] = f"A file takes 45 seconds to read, the lease is 30, and nobody renews it. After three tries the file is set aside: 3 answers paid for, and none kept. If 2% of 2 million files are that long, that's ${wasted:,.0f} for nothing, and {pct(wasted / (wasted + useful))} of the bill."
short_files = 2_000_000 - long_files  # an ordinary one takes 20 seconds, and a long one 45
weekend = (short_files * 20 + long_files * 45) / 300  # seconds, for 300 workers
tokens_in, tokens_out = short_files * 8_000 + long_files * 70_000, short_files * 500 + long_files * 1_000
once, to_a_person = useful + long_files * long_read, 1 - 0.99**12  # one quote in 100 isn't found, and a file has twelve
low, high = likely(196, 200)
ALSO[39] = [
    f"{long_read * 100:.0f} cents a read",
    f"{3 * long_files:,} of them, and not one crash",
    f"{300 * 600 // 3 // 3:,} of them are dead",  # ten minutes, 300 workers, 3 seconds a try, 3 tries
    f"about {rounded(tokens_out / 5 / weekend):} updates a second",  # one for each 5 tokens
    f"Twelve of them are about {12 * 30} tokens, so they add ${2_000_000 * 12 * 30 * 10 / 1e6:,.0f}",
    f"About {pct(to_a_person)} of them, or {rounded(2_000_000 * to_a_person, 3)} files",
    f"that's {rounded(2_000_000 * to_a_person * 2 / 60)} hours, which is four people for a year",  # at 1,800 hours each
    f"{2_000_000 * 12 // 100:,} fields. At 20 seconds each it's {rounded(2_000_000 * 12 / 100 * 20 / 3600)} hours",
    f"somewhere between {pct(low)} and {pct(high)}",
    f"only {pct(0.98**12)} of the finished files have no mistake in them, and about {rounded(short_files * (1 - 0.98**12))} have at least one",
    f"about ${rounded(once / 2)} instead of ${rounded(once)}",
    f"make {2_000_000 / weekend:.0f} claims a second",
    f"{weekend / 3600:.0f} hours for 300 of them",
    f"{tokens_in / weekend * 60 / 1e6:.0f} million tokens a minute",
    f"{rounded(tokens_in / weekend, 3)} tokens a second",
    f"files finished per hour against the {rounded(2_000_000 / weekend * 3600)}",
    f"only six in every {6 * 2_000_000 // long_files} of those would be big files",
]
