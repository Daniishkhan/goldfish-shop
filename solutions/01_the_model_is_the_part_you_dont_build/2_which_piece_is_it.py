# Exercise 1.2: Which piece is it? (about 10 minutes)
#
# Here are eight reports from the shop. For each one, write the piece that has to change
# so that it can't happen again: `"model"`, `"harness"`, `"runtime"` or `"eval"`.
#
# Two of them belong to each piece. The check only says how many you have right, so think
# before you change one.

REPORTS = {
    1: "It made up a refund policy. The real one was never "
       "in what we sent it.",
    2: "We deployed at 2pm. 14 jobs that were halfway through "
       "began again from the start.",
    3: "All 40 jobs say 'done'. We can't tell how many "
       "customers got the right amount.",
    4: "We sent it a sharp photo of a cracked lamp, and it "
       "wrote 'no damage visible'. A newer one sees the crack.",
    5: "It asked the courier's system the same question 400 "
       "times in one night.",
    6: "The manager approved it on Thursday. The job had been "
       "waiting in a program's memory, and it was gone.",
    7: "We changed the prompt because three examples looked "
       "better. Two weeks later, complaints were up.",
    8: "It had the whole Arabic letter in front of it, and it "
       "translated 'broken' as 'late'. It does that often.",
}

PIECE = {
    1: "harness",
    2: "runtime",
    3: "eval",
    4: "model",
    5: "harness",
    6: "runtime",
    7: "eval",
    8: "model",
}


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


pieces = ["model", "harness", "runtime", "eval"]
check("an answer for each report", sorted(PIECE), sorted(REPORTS))
check("reports with one of the four words beside them", sum(p in pieces for p in PIECE.values()), 8)
check("how many times you used each one", {p: list(PIECE.values()).count(p) for p in pieces}, dict.fromkeys(pieces, 2))
key = {1: "harness", 2: "runtime", 3: "eval", 4: "model", 5: "harness", 6: "runtime", 7: "eval", 8: "model"}
check("reports that you put with the right piece", sum(PIECE[n] == key[n] for n in key), 8)
