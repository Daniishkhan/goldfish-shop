# Exercise 43.5: Cost per success, customer by customer (about 45 minutes)
#
# Finance wants to know what a finished job costs for each customer. Write
# `by_customer(runs, outcomes, clerk_cents)`.
#
# A run looks like this: `{"customer": "Acme", "job": 7, "cents": 10}`. An outcome looks
# like this: `{"customer": "Acme", "job": 7, "how": "accepted"}`. They come in the order
# in which they happened.
#
# - Job numbers are the customers' own, so two customers can both have a job 7.
# - `how` is `"accepted"`, `"clerk"` or `"wrong"`. A job can have more than one outcome:
#   customs accepts it in January, and an auditor finds a mistake in March. The last one
#   counts.
# - A job has worked if its last outcome is `"accepted"` or `"clerk"`.
# - The money is everything: all runs, whatever came of them, and `clerk_cents` for each
#   time that a clerk did a job, even if it turned out wrong later.
#
# Return a list with one dict for each customer who has a run: `customer`, `jobs` (how
# many different ones were started), `worked`, and `cents` for each job that worked,
# rounded to 1 place. If none worked, `cents` is `None`.
#
# Put the customers whose money bought nothing first (`cents` is `None`), and then the
# dearest first. If two are equal, go by name.


def by_customer(runs: list[dict], outcomes: list[dict],
                clerk_cents: int) -> list[dict]:
    jobs, money, last = {}, {}, {}
    for run in runs:
        who = run["customer"]
        jobs.setdefault(who, set()).add(run["job"])
        money[who] = money.get(who, 0) + run["cents"]
    for outcome in outcomes:
        who, how = outcome["customer"], outcome["how"]
        last[who, outcome["job"]] = how
        if how == "clerk":
            money[who] = money.get(who, 0) + clerk_cents

    report = []
    for who, theirs in jobs.items():
        ends = [last.get((who, job)) for job in theirs]
        worked = sum(e in ("accepted", "clerk") for e in ends)
        each = round(money[who] / worked, 1) if worked else None
        report.append({"customer": who, "jobs": len(theirs),
                       "worked": worked, "cents": each})

    def order(row):
        nothing = row["cents"] is None
        dearest = -(row["cents"] or 0)
        return (not nothing, dearest, row["customer"])

    return sorted(report, key=order)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def run(customer, job, cents=10):
    return {"customer": customer, "job": job, "cents": cents}


def end(customer, job, how="accepted"):
    return {"customer": customer, "job": job, "how": how}


def line(customer, jobs, worked, cents):
    return {"customer": customer, "jobs": jobs, "worked": worked, "cents": cents}


check("no runs", by_customer([], [], 750), [])
check("one job, one run", by_customer([run("Acme", 7)], [end("Acme", 7)], 750), [line("Acme", 1, 1, 10.0)])
check("three tries, and then it worked", by_customer([run("Acme", 7), run("Acme", 7, 12), run("Acme", 7)], [end("Acme", 7)], 750), [line("Acme", 1, 1, 32.0)])
check("a job without an outcome still cost money", by_customer([run("Acme", 7), run("Acme", 8, 5)], [end("Acme", 7)], 750), [line("Acme", 2, 1, 15.0)])
check("a clerk's job has worked, and the clerk is paid", by_customer([run("Acme", 7)] * 3 + [run("Acme", 8)], [end("Acme", 7, "clerk"), end("Acme", 8)], 600), [line("Acme", 2, 2, 320.0)])
check("rounded to one place", by_customer([run("Acme", n) for n in (1, 2, 3, 4)], [end("Acme", n) for n in (1, 2, 3)], 750), [line("Acme", 4, 3, 13.3)])

runs = [run("Acme", 7), run("Birch", 7, 30), run("Birch", 8, 30)]
check("two customers with a job 7", by_customer(runs, [end("Acme", 7), end("Birch", 8)], 750), [line("Birch", 2, 1, 60.0), line("Acme", 1, 1, 10.0)])
check("a customer with no outcomes at all comes first", by_customer(runs, [end("Birch", 7), end("Birch", 8)], 750), [line("Acme", 1, 0, None), line("Birch", 2, 2, 30.0)])

late = [end("Acme", 7), end("Acme", 8), end("Acme", 7, "wrong")]
check("accepted in January, and wrong in March", by_customer([run("Acme", 7), run("Acme", 8)], late, 750), [line("Acme", 2, 1, 20.0)])
check("and then a clerk puts it right", by_customer([run("Acme", 7), run("Acme", 8)], late + [end("Acme", 7, "clerk")], 750), [line("Acme", 2, 2, 385.0)])
check("a clerk did it, and it was wrong", by_customer([run("Acme", 7), run("Acme", 8)], [end("Acme", 8), end("Acme", 7, "clerk"), end("Acme", 7, "wrong")], 750), [line("Acme", 2, 1, 770.0)])
check("a clerk did it twice", by_customer([run("Acme", 7)], [end("Acme", 7, "clerk"), end("Acme", 7, "wrong"), end("Acme", 7, "clerk")], 750), [line("Acme", 1, 1, 1510.0)])

many = [run("Dune", 1, 40), run("Cedar", 1, 90), run("Elm", 1, 5), run("Birch", 1, 40), run("Acme", 1, 3), run("Fern", 1, 8)]
worked = [end(name, 1) for name in ("Dune", "Cedar", "Birch", "Acme")]
check("the order", [row["customer"] for row in by_customer(many, worked, 750)], ["Elm", "Fern", "Cedar", "Birch", "Dune", "Acme"])
check("a customer whose jobs cost nothing isn't one whose money bought nothing", by_customer([run("Acme", 1, 0), run("Birch", 1, 4)], [end("Acme", 1), end("Birch", 1)], 750), [line("Birch", 1, 1, 4.0), line("Acme", 1, 1, 0.0)])
