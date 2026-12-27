# Exercise 40.3: Add up what no helper could see (about 20 minutes)
#
# Each helper has reported every customer that its borrower names. Write the function that
# sees all of the reports at once.
#
# `exposure(loans, reports, limit)` gets three things. `loans` has each borrower's loan,
# in millions. `reports` has a report for each borrower that came back, like this:
# `{"stop": "finished", "found": {"Halden Motors": 14}}`. `limit` is a share of all the
# loans, in percent. Return a dict with:
#
# - `unread`: the borrowers in `loans` whose report is missing, or has a `stop` other
#   than `finished`. Keep them in the order of `loans`, and don't use anything that's in
#   their reports.
# - `behind`: for each customer, the sum of the loans of the borrowers that name it
# - `too_much`: the customers that have more than `limit` percent of all the loans
#   behind them, the largest first
#
# Helpers copy names as they find them. `"HALDEN MOTORS"` and `" Halden Motors "` are the
# same customer, so use the name without spaces at the ends and in lower case. If a
# borrower names a customer twice, its loan still counts once.


def exposure(loans, reports, limit) -> dict:
    unread, behind = [], {}
    for borrower, loan in loans.items():
        report = reports.get(borrower)
        if not report or report["stop"] != "finished":
            unread.append(borrower)
            continue
        names = {n.strip().lower() for n in report["found"]}
        for name in names:
            behind[name] = behind.get(name, 0) + loan
    most = sum(loans.values()) * limit / 100
    too_much = [name for name in behind if behind[name] > most]
    too_much.sort(key=lambda name: -behind[name])
    return {"unread": unread, "behind": behind,
            "too_much": too_much}


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def done(**found):
    return {"stop": "finished", "found": {name.replace("_", " "): share for name, share in found.items()}}


def look(result, key):
    return result.get(key, "missing") if isinstance(result, dict) else result


loans = {"Norland": 24, "Alder": 42, "Brightwell": 18, "Corvo": 35, "Dunmore": 81}
reports = {
    "Corvo": {"stop": "finished", "found": {" Halden Motors ": 17, "Tern Books": 3}},
    "Alder": {"stop": "finished", "found": {"Halden Motors": 14}},
    "Dunmore": done(Tern_Books=2),
    "Brightwell": done(),
    "Norland": {"stop": "finished", "found": {"HALDEN MOTORS": 11, "Halden Motors": 5}},
}
got = exposure(loans, reports, limit=25)
check("all of them were read, and one had nothing to report", look(got, "unread"), [])
check("the loans behind each customer", look(got, "behind"), {"halden motors": 101, "tern books": 116})
check("more than a quarter of all the loans, the largest first", look(got, "too_much"), ["tern books", "halden motors"])
check("with a limit of 55%", look(exposure(loans, reports, limit=55), "too_much"), ["tern books"])
check("58% isn't more than 58%", look(exposure(loans, reports, limit=58), "too_much"), [])

reports["Alder"] = {"stop": "usage limit", "found": {"Halden Motors": 14}}
del reports["Dunmore"]
got = exposure(loans, reports, limit=25)
check("one was cut off, and one never came back", look(got, "unread"), ["Alder", "Dunmore"])
check("half a report doesn't count", look(got, "behind"), {"halden motors": 59, "tern books": 35})
check("the limit is still a share of all the loans", look(got, "too_much"), ["halden motors"])

got = exposure({"Corvo": 20, "Alder": 10}, {}, limit=25)
check("nobody came back", (look(got, "unread"), look(got, "behind"), look(got, "too_much")), (["Corvo", "Alder"], {}, []))
