# Exercise 22.1: How much may it pay without asking? (about 5 minutes)
#
# The support agent may pay small refunds by itself. Above a limit, it has to ask a
# person. Whatever the limit is, it may pay at most ten a day by itself, so a fooled agent
# can't go on for ever.
#
# These are Tuesday's refunds. The limit is $500, so the person is never asked, and a
# fooled agent could give away $5,000 in a day.
#
# Set `ASK_ABOVE` so that the person gets at most four questions, and a fooled agent can
# give away at most $400.

ASK_ABOVE = 500  # dollars <- change this number
ALONE_A_DAY = 10  # refunds without a person, at most

refunds = [12, 310, 25, 8, 38, 19, 95, 31, 14, 420, 22, 60, 9]

asked = [amount for amount in refunds if amount > ASK_ABOVE]
worst = ASK_ABOVE * ALONE_A_DAY

print("questions for a person:", len(asked), asked)
print(f"a fooled agent can give away ${worst:,}")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("at most four questions a day", len([r for r in refunds if r > ASK_ABOVE]) <= 4, True)
check("at most $400 a day", ASK_ABOVE * 10 <= 400, True)
