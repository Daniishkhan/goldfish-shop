# Exercise 19.1: How old may a note be? (about 5 minutes)
#
# A phone company checked 1,000 of its notes with the customers. Each line says how old
# the notes were, how many of them there were, and how many weren't true any more.
#
# The assistant uses a note up to `MAX_AGE` days old. Older than that, it asks the
# customer again, and that annoys people. With 365 days it hardly ever asks, and 9% of the
# notes that it uses are wrong.
#
# Set `MAX_AGE` so that at most 5% of the notes it uses are wrong, and it asks again for
# at most 40% of them.

MAX_AGE = 365  # <- change this number

checked = [  # (up to this many days old, notes, wrong)
    (30, 400, 4),
    (90, 300, 12),
    (180, 200, 30),
    (365, 100, 45),
]

used = [row for row in checked if row[0] <= MAX_AGE]
notes = sum(row[1] for row in used)
wrong = sum(row[2] for row in used)
for days, count, bad in checked:
    print(f"up to {days} days: {bad / count:.0%} are wrong")
print(f"used {notes} of 1000, and {wrong} of those are wrong")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("at least one age group is used", notes > 0, True)
check("at most 5% of what it uses is wrong", wrong <= 0.05 * notes, True)
check("it asks again for at most 40%", 1000 - notes <= 400, True)
