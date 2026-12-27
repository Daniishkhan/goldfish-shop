# Exercise 36.1: Undo in the right order
#
# The travel booking failed on the car rental. Right now `undo_order` runs forward
# (`flight`, `hotel`), cancelling the flight before releasing the hotel room. Change the
# marked line so compensations run in reverse order.


def unwind(steps):
    undo_order = list(reversed(steps))  # <- change this line
    return [f"cancel_{s}" for s in undo_order]


booked = ["flight", "hotel", "transfer"]
print("unwind order:", unwind(booked))


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("cancels transfer, then hotel, then flight", unwind(["flight", "hotel", "transfer"]), ["cancel_transfer", "cancel_hotel", "cancel_flight"])
check("single step", unwind(["flight"]), ["cancel_flight"])
