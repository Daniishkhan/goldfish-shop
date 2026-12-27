# Exercise 20.1: How much overlap? (about 5 minutes)
#
# The company also has 9,000 chat transcripts from its shops. They have no headings and no
# paragraphs, so they're cut every 200 words. Here are three rules that staff explained in
# them, each with the number of words from the start of the rule to the end of its
# exception.
#
# Set `OVERLAP` so that none of the three is ever cut in two. Overlap costs room, so don't
# store more than 1.5 times the words.

SIZE = 200  # words in a piece
OVERLAP = 50  # <- change this number

rules = {
    "refunds, except annual plans": 14,
    "a new phone, unless there's a debt": 35,
    "free roaming, but not on a ship": 48,
}


def parted(span: int, overlap: int) -> float:
    """How often does no piece have all of it?"""
    step = SIZE - overlap  # a new piece starts this often
    cut = sum(start + span > SIZE for start in range(step))
    return cut / step


for rule, span in rules.items():
    print(f"{rule}: {parted(span, OVERLAP):.1%} cut")
print(f"words to store: {SIZE / (SIZE - OVERLAP):.2f} times")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


cut = [rule for rule, span in rules.items() if parted(span, OVERLAP) > 0]
check("rules that can be cut in two", cut, [])
check("no more than 1.5 times the words", SIZE / (SIZE - OVERLAP) <= 1.5, True)
check("the pieces are still 200 words", SIZE, 200)
