# Exercise 5.2: Everybody gets Alice's refund
#
# A developer used a mutable default list `items=[]` on `make_order`, so Alice's item
# turns up on Bob's order. Fix the bug so every order gets its own independent `tuple` (or
# fresh `list`) when `items` isn't passed.

from dataclasses import dataclass


@dataclass(frozen=True)
class Order:
    customer: str
    items: list[str]


def make_order(customer: str, items: list[str] | None = None) -> Order:
    return Order(customer, list(items) if items is not None else [])


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


alice = make_order("Alice")
alice.items.append("refund-A")
bob = make_order("Bob")

check("Alice has her item", alice.items, ["refund-A"])
check("Bob starts empty", bob.items, [])
check("orders don't share the same list", alice.items is not bob.items, True)
