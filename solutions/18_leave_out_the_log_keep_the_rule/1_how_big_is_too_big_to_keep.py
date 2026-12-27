# Exercise 18.1: How big is too big to keep? (about 5 minutes)
#
# Every result that's bigger than `LIMIT` goes to a file, and a note of 200 tokens stays
# in the conversation. That saves room. But each time the agent needs a filed result
# again, it has to open the file, and that's an extra step.
#
# Here are the results from one morning, and how often the agent goes back to each. Set
# `LIMIT` so that the conversation stays under 8,000 tokens, with at most two extra steps.

LIMIT = 3_000  # <- change this number, in tokens

results = [  # what it is, how many tokens, times it's needed
    ("job log", 15_000, 1),
    ("column list", 2_600, 4),
    ("row counts", 900, 2),
    ("table export", 9_000, 0),
    ("old query", 1_800, 3),
    ("stack trace", 4_200, 1),
]

kept = extra = 0
for what, size, needed in results:
    filed = size > LIMIT
    kept += 200 if filed else size
    extra += needed if filed else 0
    print(f"{what}: {'in a file' if filed else 'kept'}")
print(f"{kept:,} tokens kept, {extra} extra steps")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("the conversation is under 8,000 tokens", kept < 8_000, True)
check("at most two extra steps", extra <= 2, True)
