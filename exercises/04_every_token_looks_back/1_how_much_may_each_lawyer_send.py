# Exercise 4.1: How much may each lawyer send? (about 5 minutes)
#
# Twelve lawyers share one card, with 56 GB left for notes. Each has a contract of their
# own, and each token of it takes 131,072 bytes. You're choosing the longest contract that
# the server accepts. Anything over that is refused, with a message that says so.
#
# Set `LIMIT` so that the notes of all twelve lawyers fit at once, even if each sends the
# longest contract that's allowed. And at least 95% of last year's contracts must still be
# accepted.

LIMIT = 100_000  # tokens  <- change this number

BYTES = 131_072  # for each token
ROOM = 56_000_000_000

# last year: how many contracts there were of each length
contracts = {4_000: 21, 9_000: 30, 16_000: 27, 24_000: 12,
             31_000: 6, 58_000: 3, 100_000: 1}

needed = 12 * LIMIT * BYTES
accepted = sum(n for size, n in contracts.items() if size <= LIMIT)
print(f"twelve lawyers need {needed / 1e9:.1f} GB")
print(f"accepted: {accepted} of {sum(contracts.values())}")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("the notes of all twelve fit", 12 * LIMIT * BYTES <= ROOM, True)
check("at least 95 of last year's 100 are accepted", sum(n for size, n in contracts.items() if size <= LIMIT) >= 95, True)
