# Exercise 10.1: How long do we wait? (about 5 minutes)
#
# It's the dull fix, and it needs a number. These are last Monday's bookings, and how many
# seconds each one took. The limit was 30, so three of them were cut off, though they all
# went through in the end.
#
# The model may ask twice for each visit, and a customer in the chat gives up after two
# minutes. Set `LIMIT` so that no booking is cut off, and so that two tries together take
# less than two minutes, even if both run out of time.

LIMIT = 55  # <- change this number, in seconds

TRIES = 2
PATIENCE = 120
bookings = [4, 6, 41, 9, 22, 48, 12, 7, 44, 5]

cut_off = [seconds for seconds in bookings if seconds > LIMIT]
print("cut off:", cut_off)
print("the longest wait:", TRIES * LIMIT, "seconds")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("bookings that are cut off", [s for s in bookings if s > LIMIT], [])
check("two tries take less than two minutes", TRIES * LIMIT < PATIENCE, True)
