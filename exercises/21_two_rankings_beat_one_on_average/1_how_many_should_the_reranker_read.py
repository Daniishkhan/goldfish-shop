# Exercise 21.1: How many should the reranker read? (about 5 minutes)
#
# The table has what you saw in the chapter: how many passages of each list go to the
# reranker, how many it then reads for each question, and for how many of the 500
# questions the right passage ends up in the best ten. Both searches together take 40 ms,
# and this reranker needs 6 ms for each passage.
#
# Choose a row for `TOP`. An answer from the search may take 300 ms at most, and at least
# 450 of the 500 questions have to find their passage.

TOP = 50  # <- change this number

# top of each list: (passages read, questions that find theirs)
measured = {
    5: (9, 383),
    10: (19, 432),
    20: (37, 451),
    50: (88, 427),
}


def wait(top: int) -> int:
    reads, _ = measured[top]
    return 40 + 6 * reads  # in milliseconds


for top, (reads, found) in measured.items():
    print(f"top {top:2}: reads {reads:2}, {wait(top)} ms,",
          f"finds {found} of 500")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("TOP is a row of the table", TOP in measured, True)
check("milliseconds over the limit", max(0, wait(TOP) - 300), 0)
check("questions short of 450", max(0, 450 - measured[TOP][1]), 0)
