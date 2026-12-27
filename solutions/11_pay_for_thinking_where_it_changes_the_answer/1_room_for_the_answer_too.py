# Exercise 11.1: Room for the answer too (about 5 minutes)
#
# Here are four questions, with the tokens that the slow model spent on thinking and then
# on the answer. The limit is 1,600, so two of them are cut off, and one of those never
# got as far as a first word.
#
# Set `LIMIT` so that all four answers arrive whole, and so that no question can ever take
# more than 60 seconds.

LIMIT = 4_500  # <- change this number

SPEED = 80  # tokens a second

questions = {
    "Where do I send the form?": (60, 150),
    "Is my bike insured at the station?": (900, 260),
    "A pipe burst while we were away": (1_450, 310),
    "Two policies, one accident": (3_750, 380),
}

for question, (thinking, answer) in questions.items():
    written = min(answer, max(0, LIMIT - thinking))
    print(f"{question} {written} of {answer} tokens arrive")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


whole = [question for question, (thinking, answer) in questions.items() if thinking + answer <= LIMIT]
check("answers that arrive whole", len(whole), 4)
check("the longest that a question can take is 60 seconds or less", LIMIT / SPEED <= 60, True)
