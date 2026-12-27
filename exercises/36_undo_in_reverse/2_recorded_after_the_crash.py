# Exercise 36.2: Recorded after the crash
#
# The hotel booking times out right after reserving the room on the hotel's server.
# Because `compensations.append("cancel_hotel")` comes after `book_hotel()`, the hotel is
# never cancelled during rollback. Move the marked line so the undo is recorded before
# calling `book_hotel()`.


def book_trip(book_flight, book_hotel):
    compensations = []
    try:
        compensations.append("cancel_flight")
        book_flight()
        book_hotel()
        compensations.append("cancel_hotel")  # <- move this before book_hotel()
    except TimeoutError:
        return list(reversed(compensations))
    return []


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def ok():
    return "booked"

def timeout_after_commit():
    raise TimeoutError("reply lost after hotel committed")

ran_undos = book_trip(ok, timeout_after_commit)
print("compensations run:", ran_undos)
check("hotel is cancelled too", ran_undos, ["cancel_hotel", "cancel_flight"])
