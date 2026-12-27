# Exercise 40.1: How many files for each helper? (about 5 minutes)
#
# A bank has 200 short letters to read, of 2,000 tokens each. A helper starts with 8,000
# tokens of rules and tools, before it has read anything. Give each helper one letter, and
# most of what you pay for is those rules, 200 times.
#
# Set `LETTERS_EACH` so that all of it stays within 600,000 tokens, and no helper has more
# than 50,000 in front of it.

LETTERS_EACH = 20  # <- change this number

LETTERS, SIZE, START = 200, 2_000, 8_000


def helpers(each: int) -> int:
    return -(-LETTERS // each)  # rounded up


def in_front(each: int) -> int:
    return START + each * SIZE


def total(each: int) -> int:
    return helpers(each) * START + LETTERS * SIZE


print(f"{helpers(LETTERS_EACH)} helpers,",
      f"{in_front(LETTERS_EACH):,} tokens in front of each,",
      f"{total(LETTERS_EACH):,} in all")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("all of it is within 600,000 tokens", total(LETTERS_EACH) <= 600_000, True)
check("no helper has more than 50,000", in_front(LETTERS_EACH) <= 50_000, True)
