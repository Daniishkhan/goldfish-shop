# Exercise 30.5: What the accountants needed (about 25 minutes)
#
# Write the comparison that would have found the 480 on the first morning.
#
# `compare(bank, books, letters)` gets a list of payments, `[(job, amount), ...]`, and two
# dicts from job to amount. A job can have more than one payment, and then what counts is
# their sum. Go through every job that any of the three has heard of, and return a dict
# with:
#
# - `jobs`: how many jobs there are
# - `agree`: in how many of them the bank, the books and the letter have the same amount
# - `wrong`: for each of the others, `{job: (paid, booked, told)}`. Put `None` where a
#   system has nothing at all for that job. A 0 is an entry like any other.
# - `paid_twice`: a sorted list of the jobs with more than one payment, whether or not
#   the sums agree
# - `owed`: how much we still owe customers, because their letter promises more than
#   they were paid. Count only the jobs where that's so. Don't take off what others were
#   paid too much.


def compare(bank, books, letters):
    paid, times = {}, {}
    for job, amount in bank:
        paid[job] = paid.get(job, 0) + amount
        times[job] = times.get(job, 0) + 1
    everything = paid.keys() | books.keys() | letters.keys()
    wrong, owed = {}, 0
    for job in sorted(everything):
        said = tuple(s.get(job) for s in (paid, books, letters))
        if len(set(said)) > 1:
            wrong[job] = said
        owed += max(0, letters.get(job, 0) - paid.get(job, 0))
    return {
        "jobs": len(everything),
        "agree": len(everything) - len(wrong),
        "wrong": wrong,
        "paid_twice": sorted(j for j in times if times[j] > 1),
        "owed": owed,
    }


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


report = compare([("7203", 40), ("7204", 15), ("7205", 20)], {"7203": 25, "7204": 15, "7205": 35}, {"7203": 25, "7204": 15, "7205": 35})
check("the phone company's kind of night: jobs", report.get("jobs"), 3)
check("the bank, the books and the letter agree in", report.get("agree"), 1)
check("they don't agree here", report.get("wrong"), {"7203": (40, 25, 25), "7205": (20, 35, 35)})
check("we still owe", report.get("owed"), 15)
check("paid twice", report.get("paid_twice"), [])

report = compare([("9", 40)], {"8": 25}, {"7": 30})
check("each system has a job that the others haven't", report.get("wrong"), {"9": (40, None, None), "8": (None, 25, None), "7": (None, None, 30)})
check("jobs, and how many agree", (report.get("jobs"), report.get("agree")), (3, 0))
check("a letter that promises $30, and no payment: we owe", report.get("owed"), 30)

report = compare([("b", 40), ("a", 20), ("b", 40), ("a", 20), ("c", 5)], {"a": 40, "b": 40, "c": 5}, {"a": 40, "b": 40, "c": 5})
check("two jobs have two payments each", report.get("paid_twice"), ["a", "b"])
check("one of them adds up", report.get("wrong"), {"b": (80, 40, 40)})
check("so these agree", report.get("agree"), 2)
check("and nothing is owed", report.get("owed"), 0)

report = compare([], {"x": 0}, {})
check("a 0 in the books, and nothing anywhere else", report.get("wrong"), {"x": (None, 0, None)})
check("a night without complaints", compare([], {}, {}), {"jobs": 0, "agree": 0, "wrong": {}, "paid_twice": [], "owed": 0})
