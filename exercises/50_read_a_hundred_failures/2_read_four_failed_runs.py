# Exercise 50.2: Read four failed runs (about 15 minutes)
#
# Four runs of the contract assistant, and the grader marked all of them wrong. Read each
# one, and write down the step of the first mistake that the run never put right. A search
# that finds nothing counts as a mistake, even if you'd have tried the same words. If
# nothing was left wrong, write 0: then it's the grader that was wrong.

RUNS = """
A  What's the last day to give notice to Norvik?
   1  search "Norvik notice" -> "60 days' written notice"
   2  search "Norvik end"    -> "ends on 30 June 2027"
   3  30 June minus 60 days is 1 May
   4  answers "1 May 2027"
   The grader wanted: 2027-05-01

B  What do 500 metres of Castell cable cost now?
   1  search "Castell price" -> "2024: 104 a metre"
                             -> "From January 2026: 118 a metre"
   2  500 x 104 is 52,000
   3  answers "52,000"
   The grader wanted: 59,000

C  What does Brixen pay for a late delivery?
   1  search "Brixen late"   -> error: timed out
   2  search "Brixen late"   -> "Brixen AG: see schedule C"
   3  opens schedule C of Brixten GmbH
                             -> "2% a week, 10% at most"
   4  answers "2% a week, 10% at most"
   The grader wanted: 1% a week, 5% at most

D  Who has to approve a change to the Tarn contract?
   1  search "Tarn approval" -> nothing found
   2  search "Tarn approve"  -> nothing found
   3  search "Tarn approval" -> nothing found
   4  stopped: no steps left
   The grader wanted: the head of track works
   (Tarn has a new name, and its file is under the old one.)
"""

first_mistake = {
    "A": None,  # <- a step, or 0 for the grader
    "B": None,
    "C": None,
    "D": None,
}


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("run A", first_mistake["A"], 0)
check("run B", first_mistake["B"], 2)
check("run C", first_mistake["C"], 3)
check("run D", first_mistake["D"], 1)
