# Exercise 36.1: When do you cancel again? (about 5 minutes)
#
# These bookings all timed out, and the first cancel found nothing. Then they arrived
# anyway, some of them hours later. `LOOK_AGAIN` is how many minutes after the first
# cancel you send the second one. At 5 minutes, four of them are left behind.
#
# Cancelling is free for the first 24 hours, and after that you pay for the room. Set
# `LOOK_AGAIN` so that no booking is left behind and no cancel costs anything.

LOOK_AGAIN = 12 * 60  # minutes. <- change this number

# how long after our first cancel each booking arrived
arrived_after = {
    "T-813/hotel": 1,
    "T-840/car": 48,
    "T-877/flight": 610,
    "T-902/hotel": 6,
    "T-951/train": 95,
}

left_behind = [key for key, minutes in arrived_after.items()
               if minutes > LOOK_AGAIN]
print("left behind:", left_behind)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("bookings that are left behind", left_behind, [])
check("the second cancel is still free", 0 < LOOK_AGAIN < 24 * 60, True)
