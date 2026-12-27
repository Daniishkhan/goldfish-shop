# Exercise 5.3: Parse the order at the door
#
# Write `parse_order(raw)` returning `(Order(customer, quantity, deliver_on), [])` when
# valid, or `(None, errors)` collecting every problem in a list of strings: - `customer`
# must be a non-empty `str` (after `.strip()`) - `quantity` must be an `int` (not `bool`)
# `>= 1` - `deliver_on` must be a valid ISO date string parsed with `date.fromisoformat`

from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Order:
    customer: str
    quantity: int
    deliver_on: date


def parse_order(raw: dict) -> tuple[Order | None, list[str]]:
    errors = []
    customer = raw.get("customer")
    if not isinstance(customer, str) or not customer.strip():
        errors.append("bad customer")

    qty = raw.get("quantity")
    if isinstance(qty, bool) or not isinstance(qty, int) or qty < 1:
        errors.append("bad quantity")

    when = None
    raw_date = raw.get("deliver_on")
    if not isinstance(raw_date, str):
        errors.append("bad deliver_on")
    else:
        try:
            when = date.fromisoformat(raw_date)
        except ValueError:
            errors.append("bad deliver_on")

    if errors:
        return None, errors
    return Order(customer.strip(), qty, when), []


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


ok_order, ok_errs = parse_order({"customer": "  Ada ", "quantity": 3, "deliver_on": "2027-04-01"})
check("valid order parsed", ok_order, Order("Ada", 3, date(2027, 4, 1)))
check("valid order has no errors", ok_errs, [])

min_order, min_errs = parse_order({"customer": "Ada", "quantity": 1, "deliver_on": "2027-04-01"})
check("quantity 1 is accepted", min_order, Order("Ada", 1, date(2027, 4, 1)))

zero_order, zero_errs = parse_order({"customer": "Ada", "quantity": 0, "deliver_on": "2027-04-01"})
check("quantity 0 is refused", zero_order, None)
check("quantity 0 has 1 error", len(zero_errs), 1)

bad_order, bad_errs = parse_order({"customer": "   ", "quantity": True, "deliver_on": "soon"})
check("invalid order returns None", bad_order, None)
check("collects all three errors at once", len(bad_errs), 3)
