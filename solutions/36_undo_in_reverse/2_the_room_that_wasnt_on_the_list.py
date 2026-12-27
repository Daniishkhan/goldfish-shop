# Exercise 36.2: The room that wasn't on the list (about 10 minutes)
#
# The hotel booked the room, and its answer got lost. So `book_trip` sees a
# `TimeoutError`, and the hotel isn't on the list of things to undo.
#
# Put that right. Now `cancel` will sometimes be called for a booking that was never made,
# and then it raises `NotFound`. That's fine, so go on to the next one. If `cancel` raises
# anything else, let it out as before. (Going on to the others and trying again later is
# for exercise 36.4.)
#
# `book_trip` still returns `True` when everything is booked, and `False` when the trip
# was undone.

STEPS = ("budget", "flight", "hotel", "car")


class NotFound(Exception):
    """There's no such booking."""


def book_trip(trip, api):
    undo = []
    try:
        for step in STEPS:
            key = f"{trip}/{step}"
            undo.append(key)
            api.book(key)
        return True
    except Exception as error:
        print("failed:", error)
        for key in reversed(undo):
            try:
                api.cancel(key)
            except NotFound:
                pass
        return False


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


class Api:
    def __init__(self, bad="", how="", broken=""):
        self.bad, self.how, self.broken = bad, how, broken
        self.booked, self.log = [], []

    def book(self, key):
        step = key.split("/")[1]
        if step == self.bad and self.how == "sold out":
            raise LookupError(f"the {step} is sold out")
        self.booked.append(key)
        if step == self.bad:
            raise TimeoutError(f"no answer from the {step}")

    def cancel(self, key):
        step = key.split("/")[1]
        if step == self.broken:
            raise ConnectionError(f"the {step} is down")
        if key not in self.booked:
            raise NotFound(key)
        self.booked.remove(key)
        self.log.append(step)


def attempt(trip, api):
    try:
        return book_trip(trip, api)
    except NotFound:
        return "NotFound got out"
    except Exception as error:
        return type(error).__name__


api = Api()
check("a quiet day", (attempt("T-1", api), len(api.booked)), (True, 4))
for bad in STEPS:
    api = Api(bad, "no answer")
    said = attempt("T-2", api)
    check(f"no answer from the {bad}, though it was booked", (said, api.booked), (False, []))
    api = Api(bad, "sold out")
    said = attempt("T-3", api)
    check(f"the {bad} is sold out", (said, api.booked), (False, []))
api = Api("car", "no answer")
attempt("T-4", api)
check("undone in this order", api.log, ["car", "hotel", "flight", "budget"])
api = Api("car", "sold out", broken="flight")
check("a cancel that fails for another reason isn't hidden", attempt("T-5", api), "ConnectionError")
