# Exercise 5.1: Refuse the negative quantity
#
# The parser currently accepts `quantity = 0` or `-2` because `MIN_QUANTITY` is set too
# low. Change `MIN_QUANTITY` so zero and negative quantities are refused while `1` or more
# passes.

from dataclasses import dataclass

MIN_QUANTITY = -5  # <- change this number


@dataclass(frozen=True)
class Order:
    item: str
    quantity: int


def parse_qty(raw: dict) -> tuple[Order | None, str | None]:
    qty = raw.get("quantity")
    if isinstance(qty, bool) or not isinstance(qty, int) or qty < MIN_QUANTITY:
        return None, f"quantity must be >= {MIN_QUANTITY}"
    return Order(raw["item"], qty), None


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


bad_order, err = parse_qty({"item": "book", "quantity": -2})
zero_order, err0 = parse_qty({"item": "book", "quantity": 0})
good_order, err1 = parse_qty({"item": "book", "quantity": 1})

check("negative quantity refused", bad_order, None)
check("zero quantity refused", zero_order, None)
check("quantity 1 accepted", good_order, Order("book", 1))
check("no error for valid order", err1, None)
