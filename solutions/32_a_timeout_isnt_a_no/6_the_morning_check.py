# Exercise 32.6: The morning check (about 20 minutes)
#
# Write the check that would have caught the weekend on its first morning. It gets three
# lists that don't come from the same place:
#
# - `approved`: what you owe, as a dict from the parcel to the amount
# - `payments`: what the payment API says that it has sent, like `{"id": "pay_1",
#   "parcel": "PX-7731", "amount": 240}`
# - `booked`: the IDs of the payments that are in the books
#
# `morning_check` returns a dict with these keys:
#
# - `owed` and `sent`: the two totals
# - `too_much`: for each approved parcel that got more than it was owed, how much more
# - `too_little`: for each approved parcel that got less, how much is missing. One with
#   no payment at all is missing all of it.
# - `not_approved`: the IDs of payments for a parcel that isn't in `approved`, sorted
# - `not_booked`: the IDs of payments that aren't in the books, sorted
# - `only_booked`: the IDs in the books that the payment API has never heard of, sorted


def morning_check(approved, payments, booked):
    got = dict.fromkeys(approved, 0)
    not_approved = []
    for p in payments:
        if p["parcel"] in approved:
            got[p["parcel"]] += p["amount"]
        else:
            not_approved.append(p["id"])
    gap = {parcel: got[parcel] - approved[parcel]
           for parcel in approved}
    ids = {p["id"] for p in payments}
    return {
        "owed": sum(approved.values()),
        "sent": sum(p["amount"] for p in payments),
        "too_much": {k: g for k, g in gap.items() if g > 0},
        "too_little": {k: -g for k, g in gap.items() if g < 0},
        "not_approved": sorted(not_approved),
        "not_booked": sorted(ids - set(booked)),
        "only_booked": sorted(set(booked) - ids),
    }


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def paid(*rows):
    return [{"id": id, "parcel": parcel, "amount": amount} for id, parcel, amount in rows]


def look(result, *keys):
    return {key: result.get(key, "missing") for key in keys}


approved = {f"PX-{n}": 240 for n in range(1500)}
friday = paid(*[(f"fri_{n:04}", f"PX-{n}", 240) for n in range(1500)])
saturday = paid(*[(f"sat_{n:04}", f"PX-{n}", 240) for n in range(1500)])

got = morning_check(approved, friday, [])
check("Saturday morning: owed and sent", look(got, "owed", "sent"), {"owed": 360_000, "sent": 360_000})
check("every customer has the right amount", look(got, "too_much", "too_little"), {"too_much": {}, "too_little": {}})
check("and yet: payments that aren't in the books", len(got.get("not_booked", [])), 1500)

got = morning_check(approved, friday + saturday, [])
check("Sunday morning: owed and sent", look(got, "owed", "sent"), {"owed": 360_000, "sent": 720_000})
check("customers with too much, and how much each", (len(got["too_much"]), set(got["too_much"].values())), (1500, {240}))

approved = {"PX-1": 240, "PX-2": 100, "PX-3": 80, "PX-4": 60, "PX-5": 240}
payments = paid(("p9", "PX-1", 240), ("p2", "PX-2", 70), ("p3", "PX-2", 30), ("p8", "PX-3", 50), ("p5", "PX-9", 500), ("p4", "PX-8", 10), ("p1", "PX-5", 240), ("p7", "PX-5", 24))
got = morning_check(approved, payments, ["p3", "p2", "p9", "p0", "p7", "p5", "pX"])
check("a day with a bit of everything: owed and sent", look(got, "owed", "sent"), {"owed": 720, "sent": 1164})
check("too much", look(got, "too_much"), {"too_much": {"PX-5": 24}})
check("too little, or nothing at all", look(got, "too_little"), {"too_little": {"PX-3": 30, "PX-4": 60}})
check("payments that weren't approved", look(got, "not_approved"), {"not_approved": ["p4", "p5"]})
check("payments that aren't in the books", look(got, "not_booked"), {"not_booked": ["p1", "p4", "p8"]})
check("entries for payments that don't exist", look(got, "only_booked"), {"only_booked": ["p0", "pX"]})
check("it leaves the lists as they were", (approved["PX-1"], len(payments)), (240, 8))
