# Exercise 5.2: One customer's note, on every order (about 10 minutes)
#
# One customer has an unpaid invoice, so their order gets the note "unpaid". From then on,
# every order that comes without notes of its own has "unpaid" on it as well, and the
# driver's sheet shows it to the customer.
#
# Find out why and fix it. When you're done, an order's notes belong to that order alone.
# Nothing that the rest of the program does to a list afterwards may change them, so keep
# them as a tuple.

from dataclasses import dataclass


@dataclass(frozen=True)
class Order:
    customer: str
    notes: tuple


def make_order(customer, notes=(), unpaid=False):
    notes = tuple(notes)
    if unpaid:
        notes = notes + ("unpaid",)
    return Order(customer, notes)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def notes_of(order):
    return list(order.notes)


one = make_order("Al Noor", unpaid=True)
two = make_order("Bright Homes")
three = make_order("Casa Verde", unpaid=True)
check("Al Noor, who hasn't paid", notes_of(one), ["unpaid"])
check("Bright Homes, who has", notes_of(two), [])
check("Casa Verde, who hasn't either", notes_of(three), ["unpaid"])

usual = ["call first"]
four = make_order("Dune Tiles", usual, unpaid=True)
check("notes of its own, and unpaid", notes_of(four), ["call first", "unpaid"])
check("the list that was passed in is still", usual, ["call first"])
five = make_order("Dune Tiles", usual)
usual.append("gate code 4411")
check("the list changes later, and the order doesn't", notes_of(five), ["call first"])
check("notes are kept as", [type(o.notes).__name__ for o in (one, two, four, five)], ["tuple"] * 4)
