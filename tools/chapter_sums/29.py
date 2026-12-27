"""The sums in chapter 29. tools/sums.py runs this, with its own helpers and imports already there."""

steps, kb, jobs, disk = 200, 2, 10_000, 2_000_000_000  # 2 KB a step, and a disk of 2 TB in KB
notes = steps * kb
kept = sum(n * kb for n in range(1, steps + 1))
SUMS[29] = f"An agent job reads 200 records of 2 KB, one a step, and all of its state is saved after every step. That's {kept / 1000:.0f} MB for {notes} KB of notes. At 10,000 jobs a day it's {kept * jobs / 1e6:.0f} GB a day, and a 2 TB disk is full on day {math.ceil(disk / (kept * jobs))}. Save only what changed, and it's {notes * jobs / 1e6:.0f} GB a day, before the full copies."
read = (steps * 500 * 2 + 1_000 * 10) / 1e6  # 2 KB is about 500 tokens, at $2 and $10 a million
asked = jobs // 20  # one in twenty needs a person
ALSO[29] = [
    f"{kept / 1000:.0f} MB for {notes} KB of notes",
    f"{steps * (steps + 1) // 2:,}",  # notes saved after 200 steps
    f"{kept * jobs / 1e6:.0f} GB a day",
    f"about {read * 100:.0f} cents a dispute",
    f"{asked} disputes a day",
    f"{asked * 3 // 60} hours a day, which is four people",  # 3 minutes each, at 6.5 useful hours a day
    f"{steps * 0.1:.0f} seconds on every dispute",  # a tenth of a second for each save
    f"about {asked * 3 * 42 / 1000:.0f} GB",  # three days of waiting jobs, at the 42 MB that was measured
]
