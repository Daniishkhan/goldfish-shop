# Exercise 27.1: Charge the card once
#
# This checkout node charges the card before asking for approval, so resuming after the
# manager clicks yes charges the card twice. Move the single `charges.append(order)` line
# so the card is charged only once, after approval.


class Pause(Exception):
    pass


def checkout_node(order: str, interrupt, charges: list):
    charges.append(order)  # <- move this line after the interrupt check
    approved = interrupt(f"Ship {order}?")
    if not approved:
        return "cancelled"
    return "shipped"


def run_twice(order):
    answers = []
    charges = []
    for resume in (None, True):
        if resume is not None:
            answers.append(resume)
        idx = 0

        def interrupt(_prompt):
            nonlocal idx
            if idx < len(answers):
                val = answers[idx]
                idx += 1
                return val
            raise Pause()

        try:
            status = checkout_node(order, interrupt, charges)
            return status, charges
        except Pause:
            continue
    return "waiting", charges


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


status, charges = run_twice("order-812")
print("status:", status, "charges:", charges)
check("order shipped", status, "shipped")
check("charged exactly once", charges, ["order-812"])
